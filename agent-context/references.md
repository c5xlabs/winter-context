# References

A Winter repository is read in workspaces its author never sees, installed at paths and under prefixes that each
workspace chooses. A reference has to resolve in all of them.

## Path notation (`wctx:path-notation`)

Refer to a file in another repository or context as `<context>:/<path>`:

| Context                        | Resolves to                   | Example                                                 |
| ------------------------------ | ----------------------------- | ------------------------------------------------------- |
| `workspace`                    | The workspace root            | `workspace:/AGENTS.md`                                  |
| An environment's name          | That feature environment      | `alpha:/winter/README.md`                               |
| An extension's name            | The installed extension       | `winter-canon:/voice.md`                                |
| A standalone repository's name | Its checkout in the workspace | `my-app:/context/index.md` <!-- winter-lint:example --> |

A help topic of a Winter tool has the same form without being a file: `winter:/workspace/<id>` is what
`winter workspace context <id>` prints.

The workspace's `AGENTS.winter.md` says where each extension is installed, so a reference never spells out the install
path. Absolute paths, and relative paths that climb out into a sibling repository, break as soon as a directory moves.

Within one repository, use ordinary relative links. The exception is a file that gets installed somewhere else, such as
a `SKILL.md` or an agent definition: a relative path would resolve against the installed copy, so it uses the notation
even for its own repository's files.

Between extensions, a reference is a dependency, declared under `requires` in `winter-ext.toml`. Adding one is a
maintainer's decision. A reference that only illustrates the notation carries the marker [linting.md](./linting.md)
describes instead.

## Direction (`wctx:reference-direction`)

An extension may refer to the Winter products and to the extensions it requires. A product never refers to an extension,
neither in what it ships nor in its own contributor context: whoever has only that repository must be able to follow
every reference in it. A path in the notation and a bare rule id such as `wctx:rust-errors` both count, so a product
doesn't cite the governance it follows. The workspace brings that to the agent.

A product's guidance says what its contributors need in its own words, even where a shared rule says the same. Naming a
related project by its URL, as a README does, is not a reference in this sense.

## Canonical names (`wctx:canonical-names`)

Installing an extension puts a prefix the workspace can change in front of each skill name: `commit` may be typed as
`/wf-commit` in one workspace and something else in the next. Some harnesses prefix agents too, as
`wctx:agent-frontmatter` describes. Extension documentation therefore uses the bare canonical name without a slash: "the
`commit` skill". The reader's harness lists what it is called locally.

Documentation that belongs to a workspace may use the installed name, because there it is known. An extension's README
may show a typed example when it says the prefix is configurable. A mismatch between an extension's bare names and a
workspace's installed ones is not a finding.
