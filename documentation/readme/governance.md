# Governance repositories

A governance repository holds the rules that specific application repositories are built and reviewed against. It is
bound to those repositories by name: it governs them, and it is never meant to become generic governance that any
application could adopt. A workspace may install one as an extension so its rules resolve. Its readers are finding where
the rules for their application are written, not looking for a capability to adopt.

## Shape (`wctx:readme-governance`)

A governance repository's README follows `wctx:readme-common` and takes this shape, never a product's or a Winter
extension's, even when a workspace installs it as an extension. The lede says what the repository governs and that it is
governance: rules the applications it names follow, not a product or extension to adopt. Sections follow in this order,
before the closing sections:

| Section                 | Holds                                                                                                         |
| ----------------------- | ------------------------------------------------------------------------------------------------------------- |
| `## 🎯 What it governs` | Each governed application by full URL, and that what is particular to an application stays in its own context |
| `## 🏔️ Governed by`      | The governance this repository's own rules are written to, by full URL                                        |

The README says what the governance is for, never what it contains: no list of the topics, areas, or rules it holds. If
installing it changes what a workspace runs, such as by adding lint checks, the lede says so in a sentence. When it
points into the rules, it links the entry router rather than reproducing its routes.

## Example

```markdown
# ❄️ example-context

Engineering governance for the Example suite's applications: one shared standard their agents build to and their
reviewers judge against. It is not a product to install; the applications below follow it.

## 🎯 What it governs

- **[example-api](https://github.com/example/example-api)**: the API service
- **[example-cli](https://github.com/example/example-cli)**: the command-line client

...

## 🏔️ Governed by

- **[example-canon](https://github.com/example/example-canon)**: the conventions these rules are written to

## Contributing

example-context is built by the [Winter Fleet](https://github.com/c5xlabs/winter-fleet), ...

## License

...
```
