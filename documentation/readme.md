# README files

A README is the front page of a repository for someone deciding whether to use what it holds. Every repository's README
has the same shape, so a reader who has seen one knows where to look in the next. Contributor guidance belongs in the
repository's agent context, not here; the README links to it from one section near the end.

## Shape (`wctx:readme-shape`)

The title is `# ❄️ <repository name>`. Under it, one paragraph says what the product is and what it does for the reader.
A second paragraph that restates it means the first is too vague. There is no `## Overview`. When a published
documentation site covers the product, a line linking it follows the lede, before the first section:

```markdown
📚 **Documentation:** <https://docs.example.com/>
```

Sections follow, in this order, each heading starting with an emoji:

| Section              | When                                                                                                        |
| -------------------- | ----------------------------------------------------------------------------------------------------------- |
| `## ✨ Features`     | Always: a short bulleted list of what it does; a README that introduces several products lists them instead |
| `## 🚀 Installation` | Always                                                                                                      |
| `## ⚙️ Configuration` | It has settings the reader sets: configuration keys, environment variables                                  |
| `## 🧩 How it works` | Its mechanics are not obvious from the features                                                             |
| Others               | As the product needs, such as `## ⌨️ Usage` or `## 🧭 Principles`                                            |
| `## Contributing`    | How someone can contribute                                                                                  |
| `## License`         | Always last                                                                                                 |

Skip a section that does not apply rather than reordering the rest. `Contributing` and `License` take no emoji. A new
section's emoji is a concrete thing (🧭 for principles, not 💡), not one the table already uses, and may lean on the
winter motif (🏔️, 🌨️, 🪵).

Link another repository by its full URL, never by bare name.

## Content (`wctx:readme-content`)

Installation tells the reader how to install, and stops. What the install puts where, and what becomes available
afterwards, belongs in the product's own guidance.

A README describes the product at the level a new user needs. Per-command behavior, edge cases, and exhaustive
references belong in the product's help or guidance, and the README points there. A fact the README is the only home
for, such as what data the product sends off the machine, stays, as briefly as it can be said completely.

Say what the product does for the reader, not what files or modules it contains. Make each point once, and describe the
product on its own terms rather than against its neighbours.

Nothing in it is about developing the product: building from a checkout for development, the development commands, and
the rules for running a development build go in the contributor context.

## Example

```markdown
# ❄️ winter-github

GitHub issue tooling for a Winter workspace: skills that file, refine, and label issues the way the workspace's
repositories expect.

## ✨ Features

- **Issue filing**: ...
- **Refinement**: ...

## 🚀 Installation

...

## Contributing

Read [AGENTS.md](./AGENTS.md).

## License

...
```
