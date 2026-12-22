# Automation scripts

*keywords:* automation, scripts, verify_memory, repetitive, tooling, helper script

Repeated tasks are small Python programs in [`scripts/`](scripts/), not instructions that one agent remembers for a short time.

<!--
  WHY THIS FILE EXISTS:
  an agent that does a task with five steps by hand does it a little differently each time, and each difference can cause an error.
  Also, the reasons for the steps are lost at the end of the session, so the next agent must find them again from nothing.
  A script is the cheapest permanent form of a procedure.
  You can run it, you can compare its versions, and it fails clearly when the project changes under it.
-->

## The rule

**The second time that you are about to do the same task with many steps by hand, write a script instead.**
Do not write it the first time, because you do not know yet which parts stay the same.

Look in [`scripts/`](scripts/) first, because the script possibly exists already.

## What goes in `scripts/`

Tasks that are **repeated, mechanical, and possible to verify**:

- checks that answer yes or no about the state of the repository (links, indexes, generated files that are up to date)
- data or artifact generation with a fixed set of steps
- summaries and reports that are made in the same way each time
- setup and teardown sequences in which a small error is easy
- the deployment of a binary, or the download of remote logs

These do not go here: tasks that need judgment, and tasks that run once.
Also, code that belongs to the project itself, and not to the work on it, does not go here.

## The rules for these scripts

**Python 3, and only the standard library.**
A script that needs a dependency does not run on a new clone.
If a task needs a dependency, it belongs in the code of the project, with the dependencies of the project.

**One job for each script, with the job as its name.**
`verify_memory.py`, not `utils.py`.

**A module docstring that says what the script does, how to run it, and from which directory.**
That is the documentation; do not write a second copy in another place.

**Read-only by default.**
A script that changes files says so in its name, or it needs a flag for it.

**Exit with a status that is not zero when it fails**, so that it works in a hook or in CI.

**Report what passed, not only what failed.**
If a script prints nothing when it succeeds, nobody can tell it from a script that did nothing.

**Print only printable ASCII**, by the rule in [`coding-guidelines.md`](coding-guidelines.md).
Give each printed text to `printable()` from `verify_memory.py`, which escapes each other character.
[`scripts/tests/test_ascii_output.py`](scripts/tests/test_ascii_output.py) checks the source, and it runs each script on an ASCII console.

**Delete a script when its task does not exist any more.**
An unused script becomes wrong faster than an unread document, and it fails with a wrong answer that looks correct.

**Lint the scripts like all other code.**
[`scripts/ruff.toml`](scripts/ruff.toml) applies to this directory, with the Python rules from [`coding-guidelines.md`](coding-guidelines.md):

```bash
ruff check --config memory/scripts/ruff.toml memory/scripts/
ruff format --check --config memory/scripts/ruff.toml memory/scripts/
```

## The scripts that exist

| Script | What it does |
| --- | --- |
| [`scripts/verify_memory.py`](scripts/verify_memory.py) | Checks that the internal links resolve, that the two indexes agree with the files on disk, that only `TODO.md` and temp docs link to a temp doc, and that each line of Markdown holds one sentence; markdownlint checks the other Markdown rules. Run it before you commit a documentation change. |
| [`scripts/check_ste.py`](scripts/check_ste.py) | Checks the prose for four breaks of the STE rule: sentences with more than 25 words, contractions, words that this repository replaces, and phrasal verbs. Each finding gives its STE rule number. Its findings are warnings; `--strict` makes them errors. |
| [`scripts/tests/`](scripts/tests/) | Not a script: the pytest tests of the scripts. Run them with `pipx run pytest memory/scripts`. |
| [`scripts/ruff.toml`](scripts/ruff.toml) | Not a script: the lint config for this directory, and the worked example for `coding-guidelines.md`. |

<!-- PLACEHOLDER: add one row for each script, in the same commit that adds the script. -->
