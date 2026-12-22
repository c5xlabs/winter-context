# Changes

How a change reaches a repository's default branch. Repositories differ in who writes them and what reads their history,
so delivery is a set of supported choices rather than one policy.

## Landing (`wctx:delivery-landing`)

| Choice                    | How a change lands                                                                    | Choose it when                                                                                                                                                  |
| ------------------------- | ------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Direct push               | Maintainers push to the default branch; there are no pull requests                    | Only maintainers and the agents they run write the repository, and the checks they run before pushing are enough                                                |
| Pull request, with bypass | Maintainers may push directly; everyone else, the fleet hub included, opens a request | Maintainers need to move fast while outside contributors and automation still pass the required checks before landing                                           |
| Pull request              | Every change, a maintainer's included, lands through a request                        | Every change must pass the required checks, or wait for an approval, before it lands; the repository has consumers who would feel a broken default branch first |

A pull request needs no approval unless the repository says so. Name the approval count when it is not zero, and why: an
approval earns its wait only where a second reader catches what the checks cannot.

## History (`wctx:delivery-history`)

| Choice           | What the default branch keeps                                    | Choose it when                                                                                                      |
| ---------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| Linear, rebased  | Each change's own commits, replayed in order onto the branch     | Each commit is a reviewed unit worth keeping, and readers bisect, revert, or assemble notes commit by commit        |
| Linear, squashed | One commit per change                                            | A change's branch carries working commits nobody should read later, and one commit per change is the useful unit    |
| Merge commits    | The branch's commits plus a commit recording where it was joined | Work runs on long-lived branches with several authors, and the exact commits tested on the branch must be preserved |

Published history on the default branch is either protected or rewritable. Protect it, refusing force pushes and branch
deletion, once anything outside the repository pins its commits: a workspace, a release, another repository's citation.
A maintainer may rewrite it only while nothing does, and the repository says so.

## Required checks (`wctx:delivery-checks`)

A repository either enforces its checks on the forge or relies on contributors running them. Enforce them, as required
status checks on pull requests, whenever changes land through pull requests; a request that can land red makes the
checks advisory. A repository that lands by direct push names the checks a maintainer runs before pushing.

## Declared and enforced (`wctx:delivery-declared`)

Each public repository makes one choice per dimension above and states it, with its reason, in its `CONTRIBUTING.md`
(`wctx:contributing-shape`). The forge settings enforce exactly the declared choices: the merge methods it allows, its
branch rules, its required checks, and who may bypass them. A setting the policy does not call for is turned off, so the
policy a reader finds in `CONTRIBUTING.md` is the one the forge applies.
