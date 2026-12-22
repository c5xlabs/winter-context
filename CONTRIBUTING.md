# Contributing

## Read first

- [context/authoring.md](./context/authoring.md): writing or changing a rule

## Delivery

- **Landing**: pull request, with bypass. Repository admins push to `master` directly, rebased onto the current
  upstream; everyone else, the fleet hub included, opens a pull request, merged by rebase. Automation then never lands a
  change the required checks have not passed, while maintainers keep a direct path.
- **History**: linear, rebased, and protected; `master` refuses force pushes and deletion. Each commit is one reviewed
  convention change, and workspaces install and track this branch.
- **Required checks**: `markdown`, enforced on pull requests. No approval is required: the checks and the cold
  evaluation a new rule owes cover what a second reader would catch.

## Commit messages

Conventional Commits with a subsystem scope, such as `architecture`, `standards`, `documentation`, or `delivery`, or
`winter-context` for a cross-cutting change.

## Checks

A change passes the verification methods in [context/verification/matrix.md](./context/verification/matrix.md) before it
lands. Those methods follow winter-canon's
[verifiability matrix](https://github.com/c5xlabs/winter-canon/blob/master/verifiability-matrix.md) convention, which
governs how a repository declares them.
