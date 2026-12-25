# TypeScript

What finished TypeScript is held to in every Winter application written in it. An application's own guidance adds what
is particular to it, such as a framework's file roles, and names the checks that enforce these rules there.

Generated code is free of these rules. So is code that a program only shows or tests against, such as a sample.

These rules apply to new and changed code. Existing code that breaks them is not by itself a finding against an
unrelated change.

## Tools and scripts (`wctx:typescript-scripts`)

Repository tools and scripts are written in TypeScript. Shell is only for thin glue around other tools. Existing scripts
and an application's own language aren't affected.

## Modules and visibility (`wctx:typescript-modules`)

A concept is a folder. What it keeps to itself is in the concept's `internal/`, or whatever private form the
application's framework gives it, and a check refuses an import of it from outside.

Export by name. A module that gathers others into one public surface lists each name it re-exports, without `export *`,
so a reader sees the whole of it in one place. A package that others install needs such a module. A concept inside one
application doesn't: import from the module that defines the name.

Mark a type-only import with `import type`. It counts as an import wherever a dependency rule applies.

## Types (`wctx:typescript-types`)

The compiler runs with `strict`. `any` is not a type anyone writes: a value whose shape isn't known is `unknown` until
something checks it.

A closed set of names is a union of string literals, not an `enum`. Data that lists such a set is declared `as const`,
and the type is derived from it, so the two can't drift apart.

A cast through `unknown` claims something the compiler can see is unproved. Outside tests, narrow the value or parse it
instead.

## Outside values (`wctx:typescript-outside-values`)

A value from outside the program is `unknown` until it is parsed where it enters: input, a file, a response, what a
child process returns. Parsing gives it a type, and everything further in trusts that type.

Where a newer sender may add to a set of names, the reader has a branch for a name it doesn't know.

## Errors (`wctx:typescript-errors`)

Throw only an `Error`. A failure that a caller or a person has to act on is a named subclass, or one class with a kind,
and it carries the values its message names, so a caller can match on what happened and a test can assert it without
reading text.

A plain `Error`, an assertion or a non-null `!` is for a broken invariant, where the program itself is wrong. None of
them stands between an outside value and a proper error. Tests may use them freely.

A promise is awaited, returned or handled. Nothing fails unseen.

## Ambient names (`wctx:typescript-ambient`)

Read the clock, a random source, the environment and the network only where the application's architecture puts them,
through a value passed in everywhere else.

Where the compiler knows a browser's types, a forgotten variable called `name`, `status` or `event` compiles as a
browser global. The linter refuses those names as globals.

## Warnings and suppressions (`wctx:typescript-warnings`)

ESLint runs with its recommended rules and typescript-eslint's recommended and stylistic ones. Compiler errors and lint
findings fail the application's checks. A production file has at most 400 lines.

A suppression covers one line, names one rule and gives its reason after `--`. An unused one is an error. Use
`@ts-expect-error` with a reason, never `@ts-ignore` or `@ts-nocheck`.
