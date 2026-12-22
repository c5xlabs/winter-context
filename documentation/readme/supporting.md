# Supporting repositories

A supporting repository holds something the Winter products need and nobody adopts for its own sake: a development
workspace, a mock or a test fixture, a documentation site's source, planning content. Its readers arrive from one of the
products, wanting to know what this is and, often, how to run it.

## Shape (`wctx:readme-supporting`)

A supporting repository's README follows `wctx:readme-common`. The lede says what the repository holds and names the
product it serves by full URL. When the reader runs it, `## 🚀 Getting started` comes first, with the shortest path to
seeing it work. Any other sections are the ones its reader needs, in the order they need them; it takes no Features or
Installation section to match a product. How to change the repository belongs in its contributor context.

A planning repository's README keeps the sections and plain headings the
[Planning Framework](https://github.com/c5xlabs/winter-context-planning) requires, under a title with the ❄️, and the
closing sections follow.

## Example

```markdown
# ❄️ example-fixture

A small web application with an API, a worker, and a database, for exercising the service orchestration of
[Winter Workspace](https://github.com/c5xlabs/winter-workspace).

## 🚀 Getting started

...

## Contributing

example-fixture is built by the [Winter Fleet](https://github.com/c5xlabs/winter-fleet), ...

## License

...
```
