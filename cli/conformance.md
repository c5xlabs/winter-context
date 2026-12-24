# Conformance

## The conformance check (`wctx:cli-conformance`)

Each CLI's required checks walk its whole command tree and fail on a departure from what follows. The walk starts from
root help and reads what the executable prints, so it is the same check whatever the CLI is written with. It covers
every command, because one written next year has to pass too.

| Asserted at every level it applies to                                                                                            | Rule                                           |
| -------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------- |
| `-h`, `--help`, and `help <command>` print the same text on stdout with code 0, with no network and an empty home directory      | [help.md](./help.md)                           |
| The parts of help are the ones listed, in order, with no other heading or paragraph                                              | `wctx:cli-help-levels`, `wctx:cli-root-help`   |
| Root help names no environment variable outside an `[env: …]` note                                                               | `wctx:cli-root-help`                           |
| Every command is under one heading, a group of more than ten has headings, and `Help:` is last                                   | `wctx:cli-groups`                              |
| Every command has a summary with no final period or markup, on a listing line of at most 80 columns, equal to its own first line | `wctx:cli-summaries`                           |
| Every argument and option is described, no line passes 100 columns, and no description spells out a default or a variable        | `wctx:cli-help-levels`, `wctx:cli-option-text` |
| Every command that needs an example has one, and each example parses                                                             | `wctx:cli-examples`                            |
| The common options have their fixed descriptions, and nothing else uses their names                                              | `wctx:cli-common-options`                      |
| `context`, `context topics`, and every topic listed print; `variables` and `exit-codes` are among them                           | `wctx:cli-context`                             |
| A misspelled command, option, and topic each give the error form, a `tip:` line, and code 2                                      | `wctx:cli-errors`, `wctx:cli-exit-codes`       |
| A bare CLI and a bare group print their help on stdout with code 0                                                               | `wctx:cli-exit-codes`                          |

A reviewer judges the rest: whether a summary is true and useful, whether a group's name fits what a person is doing,
whether a verb means what the table says, and whether text output says enough.

A CLI that doesn't run the check yet, or leaves an assertion out, records that as a gap in its own verification
guidance. Until it does, a reviewer reads the help of each command a change touches.

## Existing commands (`wctx:cli-adoption`)

The rules bind new and changed commands at once. A released command that departs from them isn't a finding against an
unrelated change, and it isn't renamed to conform without the maintainer's agreement.
