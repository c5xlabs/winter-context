# Packaging a shared procedure

`winter-canon:/facts-vs-methodology.md` decides when a procedure deserves a home of its own rather than living inside
one skill or agent. This is how a Winter extension lays one out.

## Layout (`wctx:shared-procedure`)

```text
skills/<name>/SKILL.md  ──┐
                          ├──> methodology/<operation>/process.md, with its assets beside it
agents/<name>.md  ────────┘
```

The procedure holds the steps, the decisions, the inputs it expects, and the output it returns. Its rubrics, schemas,
and templates sit beside it and are linked relatively. The skill and the agent are adapters that point to it, and the
procedure never points back: it has to read correctly for a caller it doesn't know about.

Facts about the thing being worked on belong to neither. They stay in the target's own context, and the procedure takes
their location as an input or finds them by following the target's entry points.

## What an adapter supplies (`wctx:procedure-adapters`)

The procedure names its operations by meaning, such as "run a fresh reviewer". Whatever depends on how it was started is
the adapter's:

| Adapter                  | Supplies                                                     |
| ------------------------ | ------------------------------------------------------------ |
| Skill                    | Translation from `$ARGUMENTS` to the procedure's inputs      |
| Agent                    | Role and runtime behavior that hold for every caller         |
| Caller spawning an agent | Inputs, restrictions for this run, and where the result goes |

So `$ARGUMENTS`, a harness's tool names, installed agent names, and one run's instructions stay out of the procedure.
Where a harness might lack something the procedure needs, the procedure says what to do without it, and the adapter
reports that it happened.
