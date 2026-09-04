# Automation scripts

*keywords: automation, scripts, verify_memory, repetitive, tooling, helper script*

Recurring chores live in [`scripts/`](scripts/) as small Python programs, not in an agent's short-term memory.

<!--
  WHY THIS FILE EXISTS:
  an agent that does a five-step chore by hand does it slightly differently every time, and every difference is a chance to get it wrong.
  Worse, the reasoning behind the steps is thrown away at the end of the session, so the next agent reconstructs it from nothing.
  A script is the cheapest durable form of a procedure: it is executable, it is diffable, and it fails loudly when the project moves underneath it.
-->

## The rule

**The second time you are about to do the same multi-step chore by hand, write a script instead.**
Not the first — you do not yet know which parts are stable.

Check [`scripts/`](scripts/) first; the chore may already be there.

## What belongs in `scripts/`

Chores that are **repetitive, mechanical, and verifiable**:

- checks that answer yes or no about the repo's own state (links, indexes, generated files being current)
- data or artifact regeneration with a fixed set of steps
- summaries and reports that are assembled the same way every time
- setup and teardown sequences that are easy to get subtly wrong

Not here: anything needing judgment, anything run once, and anything belonging to the project itself rather than to working on it.

## The rules those scripts follow

**Python 3, standard library only.**
A script needing a dependency will not run on a fresh clone.
If a task genuinely needs one, it belongs in the project's own code with the project's own dependencies.

**One job per script, named for the job.**
`verify_memory.py`, not `utils.py`.

**A module docstring saying what it does, how to run it, and from where.**
That is the documentation; do not write a second copy elsewhere.

**Read-only by default.**
One that modifies files says so in its name, or requires a flag.

**Exit non-zero on failure**, so it works in a hook or in CI.

**Report what passed, not only what failed.**
A silent success is indistinguishable from a script that did nothing.

**Deleted when the chore stops existing.**
An unused script rots faster than an unread document: it fails by giving a confident wrong answer.

**Linted like everything else.**
[`scripts/ruff.toml`](scripts/ruff.toml) governs this directory, selecting the Python rules from [`coding-guidelines.md`](coding-guidelines.md):

```bash
ruff check --config memory/scripts/ruff.toml memory/scripts/
```

## The same rule in CI

A `run:` block is a script living in YAML: it cannot be linted, run locally, or tested.
Keep `run:` to one short command and put anything longer in [`../.github/scripts/`](../.github/scripts/).
The first script to land there also brings the `shellcheck` config and its CI step, which do not exist yet — see [`coding-guidelines.md`](coding-guidelines.md).

## The scripts that exist

| Script | What it does |
|---|---|
| [`scripts/verify_memory.py`](scripts/verify_memory.py) | Checks that internal links resolve, that the two indexes match the files on disk, and that the markdown house rules hold. Run it before committing a documentation change. |
| [`scripts/ruff.toml`](scripts/ruff.toml) | Not a script: the lint config for this directory, and the worked example behind `coding-guidelines.md`. |

<!-- PLACEHOLDER: add one row per script, in the same commit that adds the script. -->
