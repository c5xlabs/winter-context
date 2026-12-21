# Product documentation

A product's users learn it from its documentation: a docs site, built-in help, guides. That documentation describes
behavior some other source defines, so it stays accurate only if it is written to follow that source.

## One source per fact (`wctx:docs-one-source`)

Every fact about the product has one authoritative home: the place a change to that behavior edits anyway, such as the
command's own help, the configuration reference, a schema or contract, or the guidance agents build against. Other
documentation narrates the fact for its reader and links to that home for the detail: exact flags, keys, defaults, and
formats. A copied detail drifts the moment its home changes, and nothing shows the drift until a user trips on it.

A rendered docs site is a view over those homes, not a fork of them, whether it is built from a folder in the repository
or lives in a repository of its own. A change that alters a fact updates its home in the same change and checks every
page that narrates it, including pages in another repository.

## State what happens (`wctx:docs-positive-contract`)

Describe when, where, and how a behavior happens, and let the absence of a stated trigger say that it happens nowhere
else. Do not list where a hook, command, flag, or setting does not apply: that set has no end, so any list of it is
incomplete, and it goes stale as neighbouring behavior appears.

> The `post-install` hook runs once per package, after the package's files are in place.

rather than

> The `post-install` hook runs after installation. It does not run on upgrade, on removal, or when the cache is rebuilt.

This governs descriptions of the product's behavior. A rule, a review, or a convention may still bound itself with an
explicit out-of-scope list, because that list is closed and sets the reader's expectations of the rule, not of the
product.
