# Releases

How a command-line product is versioned, packaged, checked, and published.

## Candidate, then stable (`wctx:release-candidate-first`)

Every stable release is first published as a candidate, a prerelease. The stable release is built from a commit whose
only difference from the latest candidate's commit is the version, so what ships as stable is what was exercised as a
candidate. Any other difference means a new candidate, not a stable release.

A candidate that failed a required check is not promoted. The next candidate supersedes it.

## Change notes (`wctx:release-change-notes`)

A change a user would notice carries a change note, committed with the change. A breaking change also carries an upgrade
note saying what the user must do. A release's notes are assembled from the committed notes, upgrade notes first, and a
stable release's notes are those of the candidate it promotes.

## Build attestations (`wctx:release-attestations`)

Every published asset carries a build provenance attestation tying it to the source revision and the build that produced
it. An asset without one is not published.

## The tag is the approval (`wctx:release-tag-approval`)

A maintainer's release tag is the approval to release. Nothing is published without the tag, and no further sign-off
follows it. Automation and agents prepare a release up to the tag; pushing it is the maintainer's act.

## Compatibility is judged against releases (`wctx:release-compatibility-reference`)

Whether a change is breaking is judged against the versions users can have installed, not against the previous commit.
Reworking behavior that no release has shipped breaks nothing; changing behavior a release shipped does, however small
the diff.

## Deferred practices (`wctx:release-deferred-practices`)

Shared governance does not require these:

- a release train on a fixed cadence
- per-release branches and patch lines
- feature flags
- automated compatibility-floor checks

Each protects users who are already on an earlier release. A product adopts one in its own guidance when it has such
users, and until then their absence is not a gap.

Even without such users, a product may finish a release, from candidate to stable, on a separate branch while its
default branch takes new work; a branch kept on for later patches is a patch line.

## Version numbers (`wctx:release-versions`)

Each independently shipped release unit follows Semantic Versioning. Everything released together shares the unit's
version: a CLI, its services, and a bundled web app do not carry separate numbers unless they ship separately. The
number communicates upgrade cost, not cadence or the completion of planned work.

- A new product starts at `0.1.0`. An existing product keeps its numbering.
- From 1.0, a patch holds backward-compatible fixes, a minor adds backward-compatible capabilities, and a breaking
  change takes a major.
- Before 1.0, a patch is still backward-compatible, and a breaking change takes a new minor with an upgrade note.
- Removing a released capability requires deprecating it in an earlier release.

When to release and when a product is ready for 1.0 are the product's own decisions.

## Tags (`wctx:release-tags`)

A stable release is tagged `vX.Y.Z` and a candidate `vX.Y.Z-rc.N`. The package metadata and the version the executable
reports both equal the tag without its leading `v`, prerelease suffix included, so a candidate reports itself as a
candidate.

## Asset layout (`wctx:release-asset-layout`)

Every release publishes its GitHub Release assets in one layout, which `winter install` reads. `{executable}` names both
the package and its executable, and `{target}` is the target triple.

- Each target has one archive, `{executable}-{target}.tar.xz`.
- Each archive has a checksum asset, `{executable}-{target}.tar.xz.sha256`, whose body begins with the archive's
  64-character hex SHA-256.
- Each archive holds a single top-level directory, `{executable}-{target}/`, with the executable at its root beside the
  license and the third-party notices.
- An archive that `winter install` fetches as a component also holds a static `component.toml` in that directory,
  declaring `handoff` and `executable`.

The layout is a contract, not an output of whatever the packaging tool does by default. A change to it is a breaking
change for `winter install` and lands only together with the matching change there.

## Runtime baseline (`wctx:release-runtime-baseline`)

Released CLIs share one set of targets and minimum systems, so no product settles its own.

| Target                       | System               |
| ---------------------------- | -------------------- |
| `x86_64-unknown-linux-musl`  | Linux, x86_64        |
| `aarch64-unknown-linux-musl` | Linux, ARM64         |
| `x86_64-apple-darwin`        | macOS, Intel         |
| `aarch64-apple-darwin`       | macOS, Apple silicon |

Linux executables are statically linked against musl and so carry no libc floor.

The macOS minimum is the oldest hosted ARM64 macOS image the packaged executable is smoke-tested on, and it is set as
the build's deployment target on both architectures. The promise never exceeds what was executed: raising or lowering
the minimum means changing the image the smoke test runs on.

macOS executables on both architectures carry an ad-hoc signature, without Developer ID signing or notarization. The
linker signs ARM64 output by default; the x86_64 build has to request it.

The packaged executable is run on a native runner for each target, without emulation. A build that succeeds, or a run on
a newer development CI image, does not establish that a target or a minimum system is supported.

A product's external tools and service-provider prerequisites are declared separately, in the product's own guidance.
They do not change this baseline, and the baseline does not imply that every provider works on every target.

## Release tooling stays with the product (`wctx:release-tooling-ownership`)

Each product implements these rules in its own repository, where its guidance holds the procedure and tooling without
referring back here (`wctx:reference-direction`). Its release checks, change-note tooling, and release workflow live in
its own repository. Its release needs no other product's repository, workflow, or credentials, and its ordinary build
and test checks need neither the release pipeline nor publishing credentials.

The checks are code with their own tests. A test shows that each failing check stops the release before anything is
published, without a live deployment or publishing credentials.

## Required checks (`wctx:release-required-checks`)

Every release runs these checks. All but the last complete before anything is published, and a failure in any of them
publishes nothing.

| Check               | A release fails when                                                                                                                       |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------------------ |
| Tag and version     | the tag is not a `wctx:release-tags` form, or the package or executable version disagrees with it                                          |
| Promotion           | a stable tag's commit differs from the latest published candidate's in anything but the version, or that candidate failed a required check |
| No replacement      | the version has already been published                                                                                                     |
| Layout and checksum | an asset's name, format, contents, or checksum deviates from `wctx:release-asset-layout`                                                   |
| Packaged smoke      | the executable extracted from a target's archive fails to run there, or misses the runtime baseline                                        |
| Sample exclusion    | a product with a development-only sample packages it, or runtime settings or `PATH` can enable it once installed                           |
| Formula             | the Homebrew formula fails to install, upgrade, run, or uninstall from a throwaway tap                                                     |
| Post-publish        | a published asset fails to download, match its checksum, or verify its attestation                                                         |

Packaged smoke runs on every target and reports the tagged version; under `wctx:release-runtime-baseline` it fails a
Linux executable with a dynamic dependency and a macOS executable with no signature or the wrong minimum. The formula
check runs in a controlled Homebrew environment, never a developer's installation, and its formula references only the
assets and checksums of the release being checked.

A published version is never replaced with different assets. When post-publish verification fails, the release stays as
published and a new candidate supersedes it.
