# Help

Help answers "which command, and how do I type it". Everything longer, or needed rarely, is a guide that `context`
prints. `-h`, `--help`, and `help <command>` print the same text at every level, on stdout, with exit code 0, and
without a network call, a workspace, or a running service.

## What each level shows (`wctx:cli-help-levels`)

Each level holds these parts in this order, and nothing else:

| Part                     | Root                 | Group                 | Command                                                      |
| ------------------------ | -------------------- | --------------------- | ------------------------------------------------------------ |
| Summary, one line        | Yes                  | Yes                   | Yes                                                          |
| Description              | No                   | At most a paragraph   | Effects, refusals, and what can't be undone, when it has any |
| `Usage:`                 | Yes                  | Yes                   | Yes                                                          |
| Commands, with summaries | Under group headings | See `wctx:cli-groups` | No                                                           |
| `Arguments:`             | No                   | No                    | Every one, described                                         |
| `Options:`               | Yes                  | Yes                   | Every one, described                                         |
| `Target options:`        | No                   | No                    | Those that only choose where the command acts                |
| `Examples:`              | No                   | No                    | See `wctx:cli-examples`                                      |
| One pointer line         | To command help      | No                    | To the `context` guide that covers it, if one does           |

The root always follows the Root column. It may have a zero-argument or options-only action alongside a child form. Show
both usage forms, but keep operands and examples on commands below root.

Below root, a node with children but no runnable form follows the Group column. A node with both a runnable form and
children follows the Command column, with the group's command listing between `Usage:` and `Arguments:`. Show both forms
under one `Usage:` heading. A command slot (`<COMMAND>`) selects a listed child. An operand slot takes data: in
`winter workspace provision <PATTERNS>...`, a word that doesn't name a child can be an environment pattern. Describe the
operands and give examples for the runnable form.

The root's pointer line is `Run 'winter hub <COMMAND> --help' for a command's details.`, with the CLI's own name. A
command's is `For guidance, run 'winter hub context work/prepare'.`

Help is plain text: no Markdown or other markup, no colour, no line over 100 columns whatever the terminal, and nothing
that depends on the machine, such as an environment variable's current value.

## What stays out of root help (`wctx:cli-root-help`)

Root help is for choosing a command. A line belongs there only if most people running the CLI need it to make that
choice. These don't, and each has another home:

- an environment variable goes beside the option it sets, and in the `variables` guide
- a setting, a mode such as offline use, or telemetry goes in a guide of its own
- a deprecated, temporary, or compatibility command goes in a guide, and in the error a person meets when they need it
- a note about one command goes in that command's help

Don't point at each guide from root help. The `context` command is listed there, and it lists them.

## Command groups (`wctx:cli-groups`)

Root help sorts every command under a heading named for what a person is doing, such as `Feature environments:`, rather
than for a component. The groups follow the order of someone's first weeks: getting started, daily work, setting things
up, administration, diagnosis. The last group is `Help:`, holding `help` and `context`.

A command group with more than ten commands uses headings too; a smaller one lists them under `Commands:`. Within a
heading, order by use: commands that read, then those that create, change, and end. Alphabetical order helps only
someone who already knows the name.

The launcher's first group is the tools it runs, since that is what most people come for.

A command that has no group is a defect, not an "Other" entry.

## Summaries (`wctx:cli-summaries`)

A summary says what the command does for the person running it. It starts with a capitalized imperative verb, has no
final period, and fits its listing line in 80 columns. The line shown in a listing is the first line of the command's
own help.

> Pause a chunk where it stands until it is resumed

Leave out who may run it, what it refuses, and how it works. Those belong to the description.

## Arguments and options (`wctx:cli-option-text`)

- A value is `<NAME>` in capitals; an optional argument is `[NAME]`, and `...` marks one that repeats.
- Every argument and option has a description, starting with a capital and without a final period.
- What a program can derive comes after the description, in clap's form and order: `[env: WH_URL]`, `[default: 200]`,
  `[possible values: a, b]`. The description doesn't repeat it. A variable that sets no option is left to the
  `variables` guide.
- A command's own options come first, then the shared ones of `wctx:cli-common-options`. `-h, --help` comes last, with
  only the root's `-V, --version` after it.

## Examples (`wctx:cli-examples`)

Below root, a command has at least one example when it takes two or more arguments, a repeated argument, or a value with
a syntax of its own, such as a pattern or `KEY=VALUE`. A runnable command below root with children also shows its own
invocation. Every command below root with `--dry-run` shows a dry run as its first example, including commands whose
preview is non-destructive.

Give one to three examples when examples are present. Each is one invocation that the CLI's own parser accepts. Quote
literal shell operators. Use literal arguments without shell expansion. For example, single-quote `'$PATTERNS'` to pass
that exact word; `"$PATTERNS"` depends on the environment. Do not use pipelines, redirections, command substitution or
command lists.

## Guides (`wctx:cli-context`)

`context` prints guides built into the executable, so they match its version and work offline.

- `context` alone prints an overview that names the guides to read next.
- `context topics` lists every guide except the index itself, one per line, as the command that prints it and when to
  read it.
- `context <topic>` prints one guide as Markdown, opening with its title. A guide to one command has that command's path
  as its id, such as `env/create`.

Every CLI has these two guides:

- `variables`: each environment variable it reads, with its effect and default
- `exit-codes`: what each code means

Asked for a guide by mistake, `help <topic>` names the `context` command that prints it.
