# Agents

An agent is one Markdown file, `agents/<name>.md`. Workspace setup renders it into the native form of each harness,
Claude Code, Codex, and OpenCode, so change the source file and never an installed copy.

## Frontmatter (`wctx:agent-frontmatter`)

An agent declares four keys:

```yaml
---
name: summarizer
description: Read a set of files and return a structured summary. Use when the material won't fit in your own context.
model: haiku
tools: [Read, Bash]
---
```

- `name` matches the filename without its extension. Setup falls back to the filename when it is missing, but write it
  down: Claude Code and Codex know the installed agent by this value, without the extension's prefix, so two extensions
  that ship the same name collide there. OpenCode knows it by the installed filename, which carries the prefix.
- `description` follows `wctx:routing-description`. An agent that only ever runs because a procedure names it declares
  `"N/A"`: nobody routes on the text, and every session would pay for it. If a session might reasonably pick the agent
  on its own, give it a real description.
- `model` is a tier label, not a vendor's model id: a built-in one, or one the workspace defines. Pick the smallest tier
  that can carry the role's reasoning. `winter:/workspace/inspect/agents` lists how labels resolve.
- `tools` is everything the agent may use across all its callers; a caller that wants less says so when it spawns the
  agent. The key is not `allowed-tools`, which is the skill spelling: on an agent it is ignored, and the agent ends up
  with every tool.

## Harness overrides (`wctx:agent-overrides`)

A `claude`, `codex`, or `opencode` block holds what only that harness understands, and the other two never see it. Leave
the blocks out unless one is needed.

Restricting tools is the usual need. Codex and OpenCode have no counterpart to `tools`, so setup drops it with a warning
and the agent runs there unrestricted. An agent that must not write says so in each harness's own terms:

```yaml
codex:
  sandbox_mode: read-only
opencode:
  permission:
    edit: deny
    bash: deny
```

A shell can write files too. An agent that needs one in OpenCode leaves out `bash: deny`, and its body says that it must
not change anything.

A block may also pin a vendor's model id when the tier's default is wrong for that harness.

## Body (`wctx:agent-body`)

Address the agent directly, in the second person. The body describes the role and how it behaves in its own runtime. It
refers to "your caller" rather than to a particular skill, and leaves out how the role fits into any one workflow,
including task-list instructions; the caller supplies those when it spawns the agent.

When the procedure is shared, the body points to it as an adapter and doesn't restate it; see
[methodology-packaging.md](./methodology-packaging.md). An agent definition is installed away from its source, so its
references use path notation (`wctx:path-notation`).
