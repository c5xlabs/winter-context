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
| A bare CLI and a bare group with no runnable form print their help on stdout with code 0                                         | `wctx:cli-exit-codes`                          |

Help must work offline. Redirecting known addresses and proxies does not block other traffic. Proving independence from
the network requires a separate run with networking disabled. Successful help leaves stderr empty.

At a command with both forms (`wctx:cli-help-levels`), check the runnable form's examples and walk every listed child.
Run bare and misspelled-command probes only at a CLI or group where only a command can follow. A misspelling in an
operand slot could run the command on real data. An option-only or zero-argument form can act when run bare. When usage
leaves the child optional or puts an operand first, require parser evidence of a pure group before either probe. Fail
the check if that evidence is missing.

Probe the three help forms separately from examples. Never execute an example or append `--help` to it: help can
short-circuit validation. Check each example against usage. Prove the original arguments select the advertised command
without running its handler. Either configure the checker with a parser executable that validates the arguments and
prints the selected command path, as Workspace does, or pass the examples directly to the production parser in tests, as
the launcher does. Record the parser evidence and any limits in the application's verification matrix, including how it
distinguishes a child command from an operand of the runnable parent.

A reviewer judges the rest: whether a summary is true and useful, whether a group's name fits what a person is doing,
whether a verb means what the table says, and whether text output says enough.

A CLI that doesn't run the check yet, or leaves an assertion out, records that as a gap in its own verification
guidance. Until it does, a reviewer reads the help of each command a change touches.

## Existing commands (`wctx:cli-adoption`)

The rules bind new and changed commands at once. Preserve explicit released compatibility contracts and test their exact
behavior. For example, Workspace records bare help on stderr with exit 2, unknown guides with exit 1 and specific stdout
prompts in `winter-workspace/context/verification/matrix.md` (`workspace:manual-gates`). A released command that departs
from them isn't a finding against an unrelated change, and it isn't renamed to conform without the maintainer's
agreement. Preserve the scope of existing authorization flags as specified in
[Common options](./commands.md#common-options-wctxcli-common-options).
