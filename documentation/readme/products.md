# Products

A README is the front page of a repository for someone deciding whether to use what it holds. Every product's README has
the same shape, so a reader who has seen one knows where to look in the next.

## Shape (`wctx:readme-shape`)

A product's README follows `wctx:readme-common`. Under the title, one paragraph says what the product is and what it
does for the reader. A second paragraph that restates it means the first is too vague. There is no `## Overview`. When a
published documentation site covers the product, a line linking it follows the lede, before the first section:

```markdown
📚 **Documentation:** <https://docs.example.com/>
```

Sections follow, in this order, before the closing sections:

| Section              | When                                                                                                        |
| -------------------- | ----------------------------------------------------------------------------------------------------------- |
| `## ✨ Features`     | Always: a short bulleted list of what it does; a README that introduces several products lists them instead |
| `## 🚀 Installation` | Always                                                                                                      |
| `## 🏔️ Quick start`   | A few commands take the reader from installed to a first result                                             |
| `## ⚙️ Configuration` | It has settings the reader sets: configuration keys, environment variables                                  |
| `## 🧩 How it works` | Its mechanics are not obvious from the features                                                             |
| Others               | As the product needs, such as `## ⌨️ Usage` or `## 🧭 Principles`                                            |

Skip a section that does not apply rather than reordering the rest.

## Content (`wctx:readme-content`)

Installation tells the reader how to install, and stops. A Winter extension's Installation takes the form in
[winter-extension.md](./winter-extension.md). What the install puts where, and what becomes available afterwards,
belongs in the product's own guidance.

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

winter-github is built by the [Winter Fleet](https://github.com/c5xlabs/winter-fleet), ...

## License

...
```
