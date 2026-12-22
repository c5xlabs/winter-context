# Skills

A skill is a directory, `skills/<name>/`, whose `SKILL.md` an agent loads when the skill is invoked.

## Self-contained or shared (`wctx:skill-shape`)

Most skills are self-contained: `SKILL.md` is the procedure. When something other than the slash command also runs the
procedure, such as an agent, the procedure moves to a file of its own and `SKILL.md` becomes a thin adapter that points
at it. `winter-canon:/facts-vs-methodology.md` says when that is warranted, and
[methodology-packaging.md](./methodology-packaging.md) says where the pieces go.

An adapter turns the invocation's arguments into the inputs the procedure declares, then tells the agent to read the
procedure and carry out every step. It doesn't summarize the steps or copy a rubric, template, or schema:

```markdown
---
description: Score a codebase against the harness maturity matrix and write a report. Use to track progress, or before a planning review.
argument-hint: "[path]"
allowed-tools: Bash, Read, Glob, Grep, Write
---

The procedure for this skill is at `<extension>:/methodology/harness-score/process.md`.

## Execute

Bind `$ARGUMENTS` to the procedure's `target`, or the current repository when empty. Read the procedure and execute
every step.
```

## Frontmatter (`wctx:skill-frontmatter`)

- `description` is always present and follows the rule below.
- `allowed-tools` lists the tools the skill needs, and `argument-hint` appears when it takes arguments.
- `name` is left out. The directory name is the skill's name.
- `model` is left out. A skill runs inside the calling session, and switching that session's model discards its prompt
  cache and can fail outright. Work that needs a different model goes to an agent.
- `disable-model-invocation: true` belongs on a skill only a person ever starts, by typing it. Its description then
  costs a session nothing. Don't set it on a skill that some document tells an agent to run, or that should answer a
  plain request such as "file an issue".

## Descriptions (`wctx:routing-description`)

The description of a skill or an agent is loaded into every session, and its only job is to help the reader decide
whether to use it. Say what it does, then when to reach for it: "Make a small, focused change to existing code. Use for
a bug fix, a tweak, or a regression repair."

Anything that wouldn't change that decision belongs in the body:

- how the work is done, beyond a broad shape that tells it apart from a sibling, such as one track or many in parallel
- why the approach is sound
- its rules or its output format
- what calls it, or where it sits in a larger workflow
- an installed prefix; use the canonical name (`wctx:canonical-names`)

Tell confusable siblings apart by naming exactly what each one acts on, such as the diff, the public docs, or
agent-facing markdown, rather than by listing what it is not for. If two still collide after that, one "not for X" is
fine.

## References out of a skill (`wctx:skill-references`)

`SKILL.md` is installed away from its source, so every reference out of it uses path notation (`wctx:path-notation`). A
skill that mentions itself uses its bare name.
