#!/usr/bin/env python3
"""Link-anchor lint for agent-facing markdown.

Resolves markdown link targets and their `#fragment` anchors, flagging:
- A fragment that matches no heading slug in the target file — `fail`.
- A relative or cross-repo link (no fragment) whose target file does not exist — `fail`.

Four link forms are handled:
  `#anchor`                      same-file anchor
  `path/to/file.md#anchor`       relative-path anchor
  `winter-foo:/path/file.md#anchor`  cross-repo canonical-notation anchor
  `workspace:/path/file.md#anchor`   workspace-root anchor

Heading slugs follow GitHub's algorithm: lowercase, strip non-word/space/hyphen
characters (backtick spans are inlined before stripping), spaces to hyphens,
duplicate headings disambiguated as `slug`, `slug-1`, `slug-2`, …  A heading
that declares its own id (`## Title {#custom-id}`) is anchored by that id.

A link a repository makes to itself by its canonical name resolves in the
checkout that holds the file, never in an installed copy. Other extensions are
found under `WINTER_WORKSPACE_DIR` by the name their manifest declares. A link to
an extension that is not installed cannot be judged, so the lint skips it.

A fragment is checked only when the target is markdown: `./main.rs#L1` needs the
file, not a heading.

Honors the `<!-- winter-lint:example -->` block marker and fenced-code-block
skip (mirroring the other markdown lints in this directory).

This is a `winter workspace lint` check: NDJSON findings on stdout, exit 0.
Also runnable standalone:
    python3 lint_link_anchors.py --repo /path/to/checkout
    python3 lint_link_anchors.py path/to/file.md ...
"""

from __future__ import annotations

import os
import re
import sys
import tomllib
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _doclint as dl  # noqa: E402

CHECK = "link-anchors"

# GitHub-style slug: strip non-word/space/hyphen chars after lowercasing.
# `\w` is `[a-zA-Z0-9_]`; hyphens and spaces are kept (spaces become hyphens).
_SLUG_STRIP_RE = re.compile(r"[^\w\s-]", re.UNICODE)

# Markup GitHub drops from heading text while keeping its content: a code span's
# ticks, and underscore emphasis outside one. Asterisks go with the punctuation.
_HEADING_MARKUP_RE = re.compile(r"`([^`]*)`|(?<!\w)(_{1,3})(?=[^\s_])(.+?)(?<=[^\s_])\2(?!\w)")

# Markdown heading line: `# Title`, `## Title`, …
_HEADING_RE = re.compile(r"^#{1,6}\s+(.*)")

# A link or image in heading text: the slug keeps a link's text and drops an image.
_HEADING_IMAGE_RE = re.compile(r"!\[[^\]]*\]\([^)]*\)")
_HEADING_LINK_RE = re.compile(r"\[([^\]]*)\]\([^)]*\)")

# The optional closing hashes of an ATX heading: `## Title ##`.
_CLOSING_HASHES_RE = re.compile(r"\s+#+\s*$")

# An explicit heading id, replacing the generated slug: `## Title {#custom-id}`.
_EXPLICIT_ID_RE = re.compile(r"\s*\{#([^\s{}]+)\}\s*$")

# Any URI scheme (`https://`, `mailto:`, `tel:`, `ftp://`, …) — not resolvable
# locally.  The `+` and `.` in the character class allow e.g. `svn+ssh:`.
_ANY_SCHEME_RE = re.compile(r"^[a-z][a-z0-9+.-]*:")

# Cross-repo context prefix, e.g. `winter-foo:/` or `workspace:/`.
_CONTEXT_RE = re.compile(r"^([a-z][a-z0-9-]*):/(.*)$")


# ── slug helpers ──────────────────────────────────────────────────────────────


def _compute_slug(text: str) -> str:
    """GitHub-style slug for a single heading text string.

    Each whitespace character is replaced individually (two spaces → two
    hyphens), and no leading/trailing hyphens are stripped — both match
    GitHub's github-slugger behaviour.
    """
    text = _HEADING_MARKUP_RE.sub(lambda m: m[3] if m[2] else m[1], text)
    text = text.lower()
    text = _SLUG_STRIP_RE.sub("", text)
    text = re.sub(r"\s", "-", text)
    return text


def _extract_heading_slugs(lines: list[str], scanner: dl.MarkdownScanner) -> set[str]:
    """Extract heading slugs from a line list, using the scanner for fence-skipping.

    Only ATX-style headings (lines starting with `#`) are recognised;
    setext-style headings (`===` / `---` underlines) are not slugged.
    """
    slugs: set[str] = set()
    counts: dict[str, int] = {}
    for _, line in scanner.iter_content_lines("\n".join(lines)):
        m = _HEADING_RE.match(line)
        if not m:
            continue
        text = _CLOSING_HASHES_RE.sub("", m.group(1)).rstrip()
        explicit = _EXPLICIT_ID_RE.search(text)
        if explicit:
            slugs.add(explicit.group(1))
            continue
        base = _compute_slug(_HEADING_LINK_RE.sub(r"\1", _HEADING_IMAGE_RE.sub("", text)))
        if not base:
            continue
        if base not in counts:
            counts[base] = 0
            slugs.add(base)
        else:
            counts[base] += 1
            slugs.add(f"{base}-{counts[base]}")
    return slugs


# ── lint class ────────────────────────────────────────────────────────────────


class LinkAnchorLint:
    """Checks markdown files for dangling link anchors and dead file targets.

    Constructor injection: `scanner` provides file collection and line parsing;
    `workspace_dir` is the absolute workspace root used to resolve links into
    other extensions and `workspace:/` links (may be None when running standalone
    without `WINTER_WORKSPACE_DIR`).
    """

    def __init__(
        self,
        scanner: dl.MarkdownScanner,
        workspace_dir: Path | None = None,
    ) -> None:
        self._scanner = scanner
        self._workspace_dir = workspace_dir
        self._slug_cache: dict[Path, set[str]] = {}
        self._name_cache: dict[Path, str | None] = {}
        self._installed: dict[str, Path] | None = None

    def _get_slugs(self, file: Path) -> set[str]:
        if file not in self._slug_cache:
            lines = self._scanner.read_lines(file)
            self._slug_cache[file] = (
                _extract_heading_slugs(lines, self._scanner) if lines is not None else set()
            )
        return self._slug_cache[file]

    def _manifest_name(self, root: Path) -> str | None:
        """The name `root` declares in its `winter-ext.toml`, if it has one."""
        if root not in self._name_cache:
            try:
                name = tomllib.loads((root / "winter-ext.toml").read_text()).get("name")
            except (OSError, UnicodeDecodeError, tomllib.TOMLDecodeError):
                name = None
            self._name_cache[root] = name if isinstance(name, str) and name else None
        return self._name_cache[root]

    def _installed_root(self, name: str, workspace_dir: Path) -> Path | None:
        """Where the extension `name` is installed, or None when it is not.

        The declared name decides, because the directory is the workspace's choice.
        A repository installed without a manifest is found by its directory name.
        """
        install_dir = workspace_dir / ".winter" / "ext"
        if self._installed is None:
            self._installed = {}
            for root in sorted(install_dir.glob("*/")):
                declared = self._manifest_name(root)
                if declared:
                    self._installed.setdefault(declared, root)
        if name in self._installed:
            return self._installed[name]
        for directory in (name.removeprefix("winter-"), name):
            root = install_dir / directory
            if root.is_dir() and self._manifest_name(root) is None:
                return root
        return None

    def _resolve_context(self, context: str, rest: str, from_file: Path) -> Path | None:
        """Resolve a `<context>:/rest` prefix to an absolute path, or None when it cannot be judged."""
        own_root = self._scanner.repo_root(from_file)
        if own_root is not None and self._manifest_name(own_root) == context:
            return (own_root / unquote(rest)).resolve()
        if self._workspace_dir is None:
            return None
        root = self._workspace_dir if context == "workspace" else self._installed_root(context, self._workspace_dir)
        return None if root is None else (root / unquote(rest)).resolve()

    def _parse_raw_target(self, raw: str) -> tuple[str | None, str | None]:
        """Split a raw link target into (file_part, fragment).

        Returns (None, None) for targets that should be skipped entirely.
        `file_part` is empty string for same-file anchors (`#anchor`).
        `fragment` is None when the link has no `#` component.
        """
        if raw.startswith("/"):
            return None, None  # root-relative, ambiguous in a single-repo lint
        if set(raw) <= {".", "…"}:
            return None, None  # ellipsis placeholder (`…`, `...`) — not a real path
        if "#" in raw:
            file_part, fragment = raw.split("#", 1)
            if not fragment:
                return None, None  # bare `#` or empty fragment — nothing to check
        else:
            file_part, fragment = raw, None
        # Cross-repo context prefixes (`winter-foo:/`, `workspace:/`) are
        # handled by `_resolve_file_part`; check them first so `workspace:/…`
        # is not mistakenly caught by the URI-scheme guard below.
        if _CONTEXT_RE.match(file_part):
            return file_part, fragment
        # Skip any other URI scheme (`https://`, `mailto:`, `tel:`, …).
        if _ANY_SCHEME_RE.match(file_part):
            return None, None
        return file_part, fragment

    def _resolve_file_part(self, file_part: str, from_file: Path) -> Path | None:
        """Resolve the file portion of a link to an absolute path.

        Returns None for cross-context refs whose workspace is unknown.
        """
        if not file_part:
            return from_file
        m = _CONTEXT_RE.match(file_part)
        if m:
            return self._resolve_context(m.group(1), m.group(2), from_file)
        return (from_file.parent / unquote(file_part)).resolve()

    def check(self, paths: list[Path], base: Path) -> list[dl.Finding]:
        findings: list[dl.Finding] = []
        for file in self._scanner.collect_markdown(paths):
            lines = self._scanner.read_lines(file)
            if lines is None:
                continue
            text = "\n".join(lines)
            exempt = self._scanner.exempt_lines(text)
            for lineno, line in self._scanner.iter_link_lines(text):
                if lineno in exempt:
                    continue
                for raw in self._scanner.raw_link_targets(line):
                    file_part, fragment = self._parse_raw_target(raw)
                    if file_part is None:
                        continue
                    resolved = self._resolve_file_part(file_part, file)
                    if resolved is None:
                        continue  # unresolvable cross-context ref — skip
                    if fragment is not None:
                        if not resolved.exists():
                            findings.append(
                                dl.Finding(
                                    check=CHECK,
                                    status="fail",
                                    message=f"dangling anchor `{raw}` — target file does not exist",
                                    file=self._scanner.relpath(file, base),
                                    line=lineno,
                                    remediation="Fix the file path, or remove the link.",
                                )
                            )
                        elif resolved.suffix == ".md":
                            slugs = self._get_slugs(resolved)
                            if fragment not in slugs:
                                findings.append(
                                    dl.Finding(
                                        check=CHECK,
                                        status="fail",
                                        message=(
                                            f"dangling anchor `#{fragment}` in `{raw}` — "
                                            f"no matching heading in target"
                                        ),
                                        file=self._scanner.relpath(file, base),
                                        line=lineno,
                                        remediation=(
                                            "Fix the anchor to match an existing heading slug, "
                                            "or remove the fragment."
                                        ),
                                    )
                                )
                    else:
                        if not resolved.exists():
                            findings.append(
                                dl.Finding(
                                    check=CHECK,
                                    status="fail",
                                    message=f"dead link `{raw}` — target does not exist",
                                    file=self._scanner.relpath(file, base),
                                    line=lineno,
                                    remediation="Fix the path or remove the link.",
                                )
                            )
        return findings


# ── entry point ───────────────────────────────────────────────────────────────


def main(argv: list[str]) -> int:
    cli = dl.LintCli()
    repo_root, paths_args = cli.parse_repo_arg(argv)
    scope = cli.resolve_scope(paths_args, repo_root)

    workspace_dir_raw = os.environ.get("WINTER_WORKSPACE_DIR")
    workspace_dir = Path(workspace_dir_raw) if workspace_dir_raw else None

    scanner = dl.MarkdownScanner()
    lint = LinkAnchorLint(scanner, workspace_dir)
    reporter = dl.NdjsonReporter()
    return reporter.emit(lint.check(scope, cli.base_dir(repo_root)))


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
