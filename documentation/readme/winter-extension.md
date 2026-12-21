# Winter extensions

A Winter extension is a repository a workspace adopts for what it adds: skills, agents, context, or hooks. Its README
shows how to install it.

## Installation (`wctx:readme-winter-extension`)

A Winter extension's README is a product's README (`wctx:readme-shape`). Its Installation shows the standalone
declaration a workspace adds to `.winter/config.toml`, then the command that installs it. When the extension needs setup
steps after that, the section is titled `## 🚀 Installation & Setup` and lists them in order.

## Example

````markdown
## 🚀 Installation

Add to the workspace's `.winter/config.toml`:

```toml
[[standalone_repository]]
name = "winter-github"
url = "git@github.com:c5xlabs/winter-github.git"
path = ".winter/ext/github"
```

Then run `winter workspace setup`.
````
