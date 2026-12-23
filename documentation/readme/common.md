# Every README

What every Winter repository's README shares, whatever it holds, so a reader who has seen one knows where to look in the
next.

## Shared rules (`wctx:readme-common`)

The title is `# ❄️ <repository name>`, or the product's name where the product is known by another, such as
`# ❄️ Winter Workspace`. One lede paragraph follows it. A product may open with a demo instead
(`wctx:readme-demo-opener`). Each section heading between the lede and the closing sections starts with an emoji: a
concrete thing (🧭 for principles, not 💡), not one another section of the same README uses, and it may lean on the
winter motif (🏔️, 🌨️, 🪵).

Link another repository by its full URL, never by bare name. An image has alt text that says what it shows, and light
and dark versions in a `<picture>` when one version would be hard to read on the other theme.

A private repository's README needs only the title and the lede, whatever shape its kind would otherwise take. Every
other README ends with two closing sections, in this order and without an emoji:

| Section           | Holds                           |
| ----------------- | ------------------------------- |
| `## Contributing` | One of the two paragraphs below |
| `## License`      | The uniform paragraph below     |

Contributor guidance is not in the README; the Contributing section is one of two paragraphs, with the repository's
name, and links its `CONTRIBUTING.md`. Use this one when the Winter Fleet has landed most of the changes on the default
branch, counting direct pushes as well as pull requests:

```markdown
<name> is built by the [Winter Fleet](https://github.com/c5xlabs/winter-fleet), whose agents write and land its changes.
Ideas and suggestions are very welcome. [CONTRIBUTING.md](./CONTRIBUTING.md) says how a change lands here.
```

Any other uses this one, even when the fleet lands an occasional change there:

```markdown
<name> is built by its maintainers and the agents they run. Ideas and suggestions are very welcome.
[CONTRIBUTING.md](./CONTRIBUTING.md) says how a change lands here.
```

The License section is the same paragraph everywhere, followed by a line on bundled third-party notices when the
repository ships them:

```markdown
Source-available under the Functional Source License 1.1 (FSL-1.1-ALv2). Each version converts to Apache License 2.0 two
years after it is made available. See [LICENSE](./LICENSE).
```
