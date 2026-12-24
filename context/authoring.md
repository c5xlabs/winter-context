# Authoring these conventions

How the rules in this repository are written, identified, and verified. Canon owns how agent context is written; read
`winter-canon:/routing.md` before changing governance prose or routing, and follow it to the canon files the change
needs.

## Scope of a rule

The rules in `architecture/` and `standards/` stay independent of application topology, and of language except in a file
named for one, such as `standards/rust.md`. A concrete realization belongs in such a file or in the application's own
guidance, not in an exception naming one consumer inside a shared rule. A shared rule may be conditional on a real
concern, such as a multi-repository atomic write; it does not require applications to invent that concern.

The rules in `agent-context/`, `cli/`, `delivery/`, and `documentation/` are contracts of the Winter suite, and they
name the Winter tools, paths, and repositories they bind.

## Drafting

`winter-canon:/voice.md` sets the voice. Two habits of a first draft are worth a pass of their own:

- **A second paragraph that restates the first.** If both feel needed, the first is too vague.
- **Positioning against siblings.** Say what this rule is. Mention a neighbour only when readers would otherwise confuse
  the two.

## Rule ids

Every rule has a stable `wctx:<slug>` id in its heading. Define an id in one heading only and cite it elsewhere as a
bare code span. Each slug is unique across this repository; resolve an id by searching for its heading. Update the
router when adding, moving, or removing a leaf.

## Enforcement

Document enforcement truthfully. Shared guidance does not supply application-specific architecture guards or test
fixtures: name an existing gate only where it actually runs, and record a missing gate as a gap in the application's own
verification guidance.

## Verification

A new rule or changed routing owes `winter-context:manual-cold-eval` before it lands, alongside the other methods in
[verification/matrix.md](./verification/matrix.md).
