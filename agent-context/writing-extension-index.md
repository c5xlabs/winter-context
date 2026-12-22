# Extension entry points

An extension's top-level `index.md` is where agents in a workspace meet it. With `load = "eager"` the whole file enters
every session; with `load = "lazy"` a session sees one line, the manifest's `description`, and opens the file when that
line applies.

## What the entry point holds (`wctx:extension-index`)

`index.md` holds what someone needs to work in a workspace that has the extension installed:

- commands they run, and files and names they will see or type
- rules they must respect while the workspace is live
- the configuration the extension reads from the workspace
- routes to deeper pages, each saying when to go there

Everything else has another home:

| Content                                                                              | Home                                                 |
| ------------------------------------------------------------------------------------ | ---------------------------------------------------- |
| Hooks, probes, and manifest details                                                  | `winter-ext.toml` and the scripts' own comments      |
| Longer setup guidance an agent follows                                               | A page under `context/`, routed from the entry point |
| Reusable procedures                                                                  | `methodology/`, routed from the entry point          |
| What the extension is for, how to install it, and the ordered setup steps after that | `README.md`, under `wctx:readme-winter-extension`    |
| Working on the extension itself                                                      | Its contributor context                              |

The test is whether a user acts on it. Nobody runs a lifecycle hook by hand, so a table of hooks doesn't belong; "start
services with `winter workspace service up`, never in the background" does.

## Eager or lazy (`wctx:extension-load`)

Choose `lazy` unless every session needs the content whatever its task is. A lazy extension declares a `description`
that says when to read it, since that line is all an agent has to go on.
