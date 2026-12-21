# CONTRIBUTING.md

A repository's `CONTRIBUTING.md` says how a change lands in it, for the people and agents making one, and it is where
the forge sends anyone who opens an issue or a pull request.

## Shape (`wctx:contributing-shape`)

Every Winter repository has a `CONTRIBUTING.md` at its root. The title is `# Contributing`. Sections follow in this
order:

| Section              | Holds                                                                                                                        |
| -------------------- | ---------------------------------------------------------------------------------------------------------------------------- |
| `## Delivery`        | The repository's choice for each dimension of [delivery/changes.md](../delivery/changes.md), and why it fits this repository |
| `## Commit messages` | The commit format and how this repository names its scopes                                                                   |
| `## Checks`          | Always the uniform paragraph below                                                                                           |

Every Winter repository's Checks section is the same paragraph. Its verifiability matrix, the list of verification
methods `winter-canon:/verifiability-matrix.md` requires, lives at `context/verification/matrix.md`: the `verification/`
domain `winter-canon:/harness-structure.md` gives a harness, in the repository's `context/` harness, routed from
`context/verification/index.md`. So the paragraph links the same place everywhere:

```markdown
A change passes the verification methods in [context/verification/matrix.md](./context/verification/matrix.md) before it
lands. Those methods follow winter-canon's
[verifiability matrix](https://github.com/c5xlabs/winter-canon/blob/master/verifiability-matrix.md) convention, which
governs how a repository declares them.
```

What a contributor follows while doing the work, such as a procedure, an authoring rule, or a test approach, has one
home in the agent context or the verifiability matrix, and `CONTRIBUTING.md` links it rather than restating it.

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
