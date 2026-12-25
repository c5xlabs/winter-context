# Output, errors, and stability

## Output (`wctx:cli-output`)

For released stream and exit exceptions, see [Existing commands](./conformance.md#existing-commands-wctxcli-adoption).

Stdout carries the result and nothing else. Progress, warnings, prompts, and errors go to stderr. A command that changes
something says what is now true in a line or two, and names the next command when there is an obvious one. An empty list
says so in text and is an empty array in JSON; it isn't a failure.

Output is plain when it isn't going to a terminal or `NO_COLOR` is set, and colour is never the only sign of anything.

## Errors (`wctx:cli-errors`)

An error says what was wrong with what the person typed or asked for, then what to do. A usage error has this form:

```text
error: unknown command 'chnk'
tip: did you mean 'chunk'?
Usage: winter hub [OPTIONS] <COMMAND>
For help, run 'winter hub --help'.
```

- The first line starts with `error:`, in lower case, and quotes the offending input when there is any.
- `tip:` offers up to three close names for a mistyped command, option, value, or topic. Leave it out when nothing is
  close. A suggestion is never run.
- Any other failure has the `error:` line, then a `tip:` line when there is a next step, and no usage.

Nothing on stderr shows a secret, a stack trace, or an internal type name.

## Exit codes (`wctx:cli-exit-codes`)

| Code  | Means                                                                                                                      |
| ----- | -------------------------------------------------------------------------------------------------------------------------- |
| `0`   | The command succeeded, including help printed by a bare CLI or group that requires a child command                         |
| `1`   | It failed, was refused, was declined at a prompt, or named something that does not exist, such as an unknown chunk id      |
| `2`   | The command line is wrong: an unknown command, option, or topic, a value the option does not accept, or a missing argument |
| `130` | Interrupted, where a command promises to tell that from failure                                                            |

A command with a runnable form follows that form’s rules when no child is named, even if it takes only options or no
arguments. See [checking mixed forms](./conformance.md).

A command that passes on another program's code says so in its help.

## What scripts may rely on (`wctx:cli-stability`)

Scripts and agents may rely on command and option names, argument order, exit codes, which stream is used, and the
fields of `--json`. A change to any of these is judged by `wctx:release-compatibility-reference` and
`wctx:release-versions`. A JSON reader ignores fields it doesn't know, so adding one breaks nothing.

They may not rely on help, error wording, or text output, which improve at any time. Something a script needs from them
is a reason to add it to `--json`.

A renamed command or option keeps its old name working, left out of help, until a release that may break. That includes
renaming one to meet `wctx:cli-command-names` or `wctx:cli-common-options`.
