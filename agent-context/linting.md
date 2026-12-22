# Markdown lints

This extension contributes four checks to workspace lint, run over the selected scope by `winter workspace lint`. They
live in [scripts/](./scripts/).

| Script                   | Check id                           | Reports                                                                                      |
| ------------------------ | ---------------------------------- | -------------------------------------------------------------------------------------------- |
| `lint_path_notation.py`  | `path-notation`                    | A path in a code span that crosses repositories without the notation of `wctx:path-notation` |
| `lint_doc_references.py` | `doc-references`                   | A page under `context/` or `methodology/` that nothing routes to                             |
| `lint_link_anchors.py`   | `link-anchors`                     | A link whose file or heading doesn't exist                                                   |
| `lint_markdown_style.py` | `markdown-format`, `markdown-lint` | What `dprint` and `rumdl` report about Markdown under the repository's own configuration     |

Unrouted pages are judged from the links that lead out of the root `AGENTS.md`, `CLAUDE.md`, `index.md`, `README.md`,
and `CONTRIBUTING.md`, out of every `SKILL.md`, and out of the definitions in the root `agents/`. A repository's own
directories never count as crossing, even when one is named like another repository.

Raw paths and unrouted pages are warnings, because both have honest exceptions. The rest fail.

## Marking an illustration

Fenced code is never checked for references. Elsewhere, `<!-- winter-lint:example -->` exempts a reference that only
illustrates a form. It covers the block it sits in, meaning the run of non-blank lines around it, so put it at the end
of the paragraph. In a table it goes inside a cell and exempts every row, so keep illustrations and real routes in
separate tables.

For anything broader, a repository declares `[lint.ignore]` in its own `winter-ext.toml`. TOML can't hold both that
table and `lint = [...]`, so an extension that also contributes scripts lists them in the table:

```toml
[lint]
scripts = ["scripts/check.py"]

[lint.ignore]
paths = ["samples/**"]
```

## Markdown style

A repository opts in to the style check by committing `dprint.json`, `.rumdl.toml`, or both. If a tool isn't installed,
the check warns that the repository went unchecked. Exclude deliberately malformed fixtures in both configurations. The
other three checks skip `fixtures/`, `build/`, and `dist/` directories.

## Limits

- Unrouted pages are found only when a whole repository is in scope. A run over changed files checks just the links
  those files contain, so renaming a heading can break an unchanged page unnoticed.
- A link into another extension is checked against the copy installed under `.winter/ext/`, and skipped when there is
  none. A misspelled extension name therefore goes unnoticed.
- Reference-style links (`[text][label]`) aren't checked, and an anchor to an underlined heading is reported as missing;
  use inline links and `#` headings.

## Running and changing them

Each script also runs on its own, against any checkout:

```bash
python3 agent-context/scripts/lint_link_anchors.py --repo /path/to/checkout
```

They need only Python 3.11 or later, so they run wherever the extension is installed; keep it that way. Their tests are
`winter-context:lint-tests` in the [verification matrix](../context/verification/matrix.md).
