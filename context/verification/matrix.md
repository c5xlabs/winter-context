# Verifying winter-context

These methods verify this governance repository, not the applications that consume its rules. Each consuming application
owns its concrete verification matrix under `winter-canon:/verifiability-matrix.md`.

## Commands

Run from this repository's worktree root.

| Method                           | Command                                                 |
| -------------------------------- | ------------------------------------------------------- |
| `winter-context:markdown-format` | `npx --yes dprint@0.55.2 check`                         |
| `winter-context:markdown-lint`   | `uvx rumdl@0.2.54 check .`                              |
| `winter-context:lint-tests`      | `python3 -m unittest discover -s agent-context/scripts` |

[CI](../../.github/workflows/check.yml) runs all three on every pull request and on `master`. Change a tool version in
both files. The lint tests need Python 3.11 or later and nothing else.

The markdown tools require network access on first acquisition and use their caches afterward. Formatting is applied
with `npx --yes dprint@0.55.2 fmt`.

## Manual testing

### References (`winter-context:manual-references`)

Starting from [index.md](../../index.md), follow every routing branch. Check that every rule leaf is reached, every
local link and anchor resolves, and every `wctx:` citation has exactly one defining heading.

Resolve foreign canon references against the operator's available `winter-canon`. A pass leaves no broken reference,
unreachable rule, or duplicate definition.

### Self-conformance (`winter-context:manual-self-conformance`)

Hold this repository to the conventions it ships and to its own authoring rules. Check every rule against the "Scope of
a rule" and "Enforcement" sections of [authoring.md](../authoring.md). Check `README.md` against `wctx:readme-common`
and `wctx:readme-governance`, and `CONTRIBUTING.md` against `wctx:contributing-shape`. Read the repository's GitHub
settings with `gh api repos/c5xlabs/winter-context` and `gh api repos/c5xlabs/winter-context/rulesets`, and check that
they enforce exactly the delivery `CONTRIBUTING.md` declares, under `wctx:delivery-declared`. Check the GitHub
description, homepage, and topics against `wctx:github-description`, `wctx:github-homepage`, and `wctx:github-topics`. A
pass leaves no rule, section, setting, or topic that departs from the rule it falls under.

### Behavior (`winter-context:manual-cold-eval`)

Use `winter-canon:/evaluating-harness-changes.md` for a new rule or changed routing. Give fresh agents realistic tasks
through this repository's entry point, without naming the rule being tested. Observe whether each agent reaches the
relevant leaf and applies it correctly, including clean counterexamples. Both discovery and behavior must pass; record
the scenario, separate verdicts, and run count with the delivery evidence.

## Tools

`tool:governance-context` — the operator makes `winter-canon` available to resolve its path references. Governance
checks need no running application, database, or application provisioning. No application lifecycle command is supplied
by this repository.
