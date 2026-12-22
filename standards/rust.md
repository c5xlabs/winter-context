# Rust

What finished Rust is held to in every Winter application written in it. An application's own guidance adds what is
particular to it, such as which modules may touch the process, and names the checks that enforce these rules there.

A crate that only serves the repository's own development and never ships is free of `wctx:rust-modules` and
`wctx:rust-errors`.

## Modules and visibility (`wctx:rust-modules`)

Modules are private unless something outside needs them. A library's public surface is the list of named re-exports in
its `lib.rs`, without globs, so a reader sees the whole of it in one place.

A module `x` is `x.rs`, with its children in `x/`. There is no `mod.rs`.

## Errors (`wctx:rust-errors`)

An error is a `thiserror` enum or struct that carries the values its message names, so a caller can match on what
happened and a test can assert it without reading text. A `String` is not an error type anywhere another module can see
it.

An error type may implement `Display` and `Error` by hand when the derive can't express it; say why where it does.

## Panics (`wctx:rust-panics`)

Nothing that comes from outside the program can make it panic. That covers user input, files, the network, and what a
child process returns: no `unwrap`, `expect`, or `panic!` stands between such a value and a proper error.

A panic is for a broken invariant, where the program itself is wrong. Tests may panic freely.

## Unsafe code (`wctx:rust-unsafe`)

Each `unsafe` block carries a comment that says why it is sound, not what it does. Using `unsafe` in a new place is a
design decision, raised in review rather than slipped in as a local fix.

## Warnings (`wctx:rust-warnings`)

Code is formatted by rustfmt, and compiler and Clippy warnings fail the application's checks.
