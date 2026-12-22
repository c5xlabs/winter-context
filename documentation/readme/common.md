# Every README

What every Winter repository's README shares, whatever it holds, so a reader who has seen one knows where to look in the
next.

## Shared rules (`wctx:readme-common`)

The title is `# ❄️ <repository name>`, or the product's own name when it has one, such as `# ❄️ Winter`. One lede
paragraph follows it. A product may open with a demo instead (`wctx:readme-demo-opener`). Each section heading between
the lede and the closing sections starts with an emoji: a concrete thing (🧭 for principles, not 💡), not one another
section of the same README uses, and it may lean on the winter motif (🏔️, 🌨️, 🪵).

Link another repository by its full URL, never by bare name. An image has alt text that says what it shows, and light
and dark versions in a `<picture>` when one version would be hard to read on the other theme.

Two closing sections end every README, in this order and without an emoji:

| Section           | Holds                       |
| ----------------- | --------------------------- |
| `## Contributing` | The uniform paragraph below |
| `## License`      | The license                 |

Contributor guidance is not in the README; the Contributing section is the same paragraph in every Winter repository,
with the repository's name, and links its `CONTRIBUTING.md`:

```markdown
<name> is built by the [Winter Fleet](https://github.com/c5xlabs/winter-fleet), whose agents write and land its changes.
Ideas and suggestions are very welcome. [CONTRIBUTING.md](./CONTRIBUTING.md) says how a change lands here.
```
