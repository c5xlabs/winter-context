# ❄️ winter-context

Engineering governance for the applications of the Winter suite: one shared standard that their agents build to and
their reviewers judge against, so every application is engineered the same way. It is not an extension a workspace
adopts for a capability; the applications below follow it. Installing it does add its Markdown checks to the workspace's
lint.

## 🎯 What it governs

- **[winter](https://github.com/c5xlabs/winter)**: the platform of agentic development tools, which installs and runs
  the others
- **[winter-workspace](https://github.com/c5xlabs/winter-workspace)**: an agentic development workspace, where agents
  create and manage their own environments
- **[winter-fleet](https://github.com/c5xlabs/winter-fleet)**: orchestration for autonomous fleets of coding agents

Its repository conventions apply to every Winter repository its maintainers write; extensions that others write for
Winter are theirs to govern. What is particular to one application stays in that application's own context.

## 🏔️ Governed by

- **[winter-canon](https://github.com/c5xlabs/winter-canon)**: universal conventions for agent-facing markdown and
  harness structure, which these rules are written to

## Contributing

winter-context is built by the [Winter Fleet](https://github.com/c5xlabs/winter-fleet), whose agents write and land its
changes. Ideas and suggestions are very welcome. [CONTRIBUTING.md](./CONTRIBUTING.md) says how a change lands here.

## License

Source-available under the Functional Source License 1.1 (FSL-1.1-ALv2). Each version converts to Apache License 2.0 two
years after it is made available. See [LICENSE](./LICENSE).
