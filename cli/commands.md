# Commands and options

## Names (`wctx:cli-command-names`)

A command that manages one kind of thing is `<noun> <verb>`, with the noun singular: `chunk list`, `env create`. A
command that acts on what the CLI is for is a verb alone, such as `status`, `fetch`, or `login`. Words are lowercase and
joined by hyphens. Abbreviations are refused, because accepting `chu` today takes the name from a later command.

Use these verbs for these meanings. Another verb is right only for another meaning.

| Verb               | Means                                                            |
| ------------------ | ---------------------------------------------------------------- |
| `list`, `get`      | Read many, or one                                                |
| `create`, `edit`   | Make a record, or change the fields given                        |
| `delete`           | End a record for good                                            |
| `retire`, `enable` | Take a record out of use, keeping its history, and bring it back |
| `add`, `remove`    | Put a thing into a set or a configuration, and take it out       |
| `set`, `unset`     | Give one setting a value, or return it to its default            |
| `apply`, `export`  | Take in a document, or print one that `apply` accepts            |
| `pause`, `resume`  | Hold something and let it go on                                  |

One thing has one name across the CLIs: a repository is `repo` as a command and "repository" in prose.

A command released under another name keeps it: see `wctx:cli-stability`.

## Common options (`wctx:cli-common-options`)

An option in this table means the same everywhere and uses the same description. No other option takes its name or its
short form.

| Option               | Description in help                                                                | Where                                                 |
| -------------------- | ---------------------------------------------------------------------------------- | ----------------------------------------------------- |
| `-h, --help`         | `Print help`                                                                       | Every level                                           |
| `-V, --version`      | `Print version`                                                                    | Root                                                  |
| `-v, --verbose`      | Says what is reported on stderr                                                    | Root, if the CLI has diagnostics                      |
| `--json`             | `Print the result as one JSON document`, or `Print each event as one line of JSON` | Every command whose result a script could read        |
| `--dry-run`          | `Report what would change, and change nothing`                                     | Every command that can remove several things          |
| `--yes`              | `Skip the confirmation prompt`                                                     | Commands that prompt or require explicit confirmation |
| `--force`            | Names the refusal it overrides or the legacy prompt it skips                       | Refusal overrides and released prompt-only aliases    |
| `--limit`            | Says what is counted                                                               | Lists that page                                       |
| `--since`, `--until` | A window that includes its start and excludes its end                              | Reads over time                                       |

`--yes` answers a confirmation prompt or supplies required authorization when the command never prompts. It never
overrides a refusal. A new `--force` accepts a loss the command would otherwise refuse and implies `--yes`. A question
that gets no answer because standard input has ended is a no: the command exits 1 and names the option to give.

If a released `--force` only skips confirmation, keep it as an alias for `--yes`. Neither spelling overrides a refusal.

For a released mixed JSON stream, use `Print the result as JSON after any event lines`. State when the events appear in
the command description.

A secret is read from standard input or a file. It is never an argument or option, where the process list and shell
history would keep it.

## Where a command acts (`wctx:cli-target`)

Options that choose the server, tenant, runner, or directory have one name each across a CLI and are listed under
`Target options:`. The value comes from the option, then its environment variable, then the workspace's configuration,
then the user's, then the default. A command never guesses between several candidates: it fails and lists them.

## Environment variables (`wctx:cli-variables`)

A variable starts with a prefix the product owns, such as `WINTER_`, `WH_`, or `WR_`, except where it follows a
convention shared beyond Winter, such as `NO_COLOR` or `XDG_CACHE_HOME`. One that sets an option appears beside it.
Every one appears in the `variables` guide.

## Completion (`wctx:cli-completion`)

Shell completion is optional. A CLI that offers it has `completion <shell>`, which prints a script generated from the
same command tree as its help, listed under `Help:`.
