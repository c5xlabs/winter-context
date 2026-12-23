# CONTRIBUTING.md

A repository's `CONTRIBUTING.md` says how a change lands in it, for the people and agents making one, and it is where
the forge sends anyone who opens an issue or a pull request.

## Shape (`wctx:contributing-shape`)

Every public Winter repository has a `CONTRIBUTING.md` at its root. The title is `# Contributing`. Sections follow in
this order:

| Section              | Holds                                                                                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `## Read first`      | Only when a contributor must read guidance before changing something: a link to each, with when to read it                   |
| `## Delivery`        | The repository's choice for each dimension of [delivery/changes.md](../delivery/changes.md), and why it fits this repository |
| `## Commit messages` | The commit format and how this repository names its scopes                                                                   |
| `## Checks`          | The form below for this kind of repository                                                                                   |

The Checks section takes one of three forms:

- **A planning repository** keeps no `context/`, so it lists its commands.
- **A Winter product**, which is winter, winter-workspace, or winter-fleet, has only the first sentence of the paragraph
  below. The rest cites governance the product follows, which `wctx:reference-direction` keeps out of it.
- **Every other repository** has the whole paragraph.

The repository's verifiability matrix, the list of verification methods `winter-canon:/verifiability-matrix.md`
requires, lives at `context/verification/matrix.md`: the `verification/` domain `winter-canon:/harness-structure.md`
gives a harness, in the repository's `context/` harness, routed from `context/verification/index.md`. So the paragraph
links the same place everywhere:

```markdown
A change passes the verification methods in [context/verification/matrix.md](./context/verification/matrix.md) before it
lands. Those methods follow winter-canon's
[verifiability matrix](https://github.com/c5xlabs/winter-canon/blob/master/verifiability-matrix.md) convention, which
governs how a repository declares them.
```

What a contributor follows while doing the work, such as a procedure or an authoring rule, has one home in the agent
context, and `CONTRIBUTING.md` links it from `## Read first` rather than restating it.

## Example

```markdown
# Contributing

## Delivery

- **Landing**: pull request, with bypass. Maintainers push directly; the fleet hub and everyone else open a pull
  request, so automation always passes the required checks.
- **History**: linear, rebased, and protected. Each commit is a reviewed unit, and workspaces pin this branch.
- **Required checks**: `markdown`, enforced on pull requests. No approval is required.

## Commit messages

Conventional Commits with a scope: the subsystem changed, or the repository name for a cross-cutting change.

## Checks

A change passes the verification methods in [context/verification/matrix.md](./context/verification/matrix.md) before it
lands. ...
```
