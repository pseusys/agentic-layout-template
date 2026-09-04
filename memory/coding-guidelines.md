# Coding guidelines

*keywords: style, lint, ruff, clippy, rustfmt, staticcheck, shellcheck, hadolint, imports, type hints, magic numbers, line length*

How code is written here, per language.
Workflow rules — what to edit, when to abstract, what to re-run — are in [`dos-and-donts.md`](dos-and-donts.md); this file is about the code itself.

<!--
  HOW TO USE THIS FILE:
  the "Everywhere" section holds rules that do not depend on the language, and is close to ready as written.
  Below it, DELETE THE SECTIONS FOR LANGUAGES THIS PROJECT DOES NOT USE, and add one for any it does that is missing.
  A guideline for a language nobody writes here is read once and then teaches that the whole file is aspirational.

  THE FORMAT, AND KEEP IT UNIFORM: every section is a bullet list.
  Each bullet opens with the rule as a bold imperative, and the reason for it follows on its own indented lines beneath.
  A rule that needs no reason is a bullet with only the bold part, which is normal and better than padding it out.
  One sentence per line, as everywhere in this repository.
  Prose belongs above the list as a preamble, not between the bullets.

  EVERY LANGUAGE SECTION OWES THREE THINGS: the rules, the linter that enforces them, and the config file that holds the linter's settings.
  A rule with no linter behind it survives about a month.
  Where a rule genuinely cannot be linted, say so in the rule, so nobody assumes the tooling has it covered.
-->

## Everywhere

- **Generate nothing that is not used.**
  No functions, constants, variables, types or traits that nothing calls.
- **Comments describe the code, never how it came to be.**
  No notes about the generation process, no "updated to handle X", no changelog in a docstring.
  History goes in [`../CHANGELOG.md`](../CHANGELOG.md), reasoning in `memory/`.
- **One documentation comment per file, per type, per function.**
  Not per line, and it points at `memory/` for the why.
- **No backward-compatibility or migration code**, unless it is explicitly asked for.
  Delete the old path in the same commit as the new one.
- **Named constants instead of magic numbers.**
  A literal that appears in a comparison, or twice anywhere, is a constant that has not been named yet.
- **Imports at the top of the file, never inline.**
  Import individual names rather than modules, and refer to them directly rather than by a fully-qualified path.
- **Prefer importing over invoking.**
  When one file in this project needs another, import it; do not shell out to it, re-exec it, or read its output.
- **Prefer long lines to broken ones**, wherever the linter does not specifically enforce otherwise.
  The exception is markdown, which is one sentence per line — see [`dos-and-donts.md`](dos-and-donts.md).
- **Test code lives in its own tree, mirroring the source tree.**
  Test-only helpers never sit in the sources they exercise.
- **Do not embed generated content in code.**
  Configuration, environment files and fixtures live as separate template files, not as string literals inside a program.

## Python

- **Concurrency is written with `async`, not threads**, unless the workload is genuinely CPU-bound.
- **Type hints wherever the language allows them.**
- **`from module import name`, not `import module`**, so call sites read as the name and not the path.
  Standard-library imports follow the same rule, and go at the top with everything else.
- **Constants at module level, in `UPPER_SNAKE_CASE`**, above the first function.
- **Linted with `ruff`.**
  The config for the automation scripts in this repo is [`scripts/ruff.toml`](scripts/ruff.toml); project code carries its own copy at its package root.

## Rust

<!-- DELETE THIS SECTION if the project has no Rust. -->

- **Implementations are clean, short, correct and efficient**, in that order of priority.
- **Documentation comments on every file, function, trait and struct.**
- **Macros in preference to repetitive boilerplate**, wherever a generalization exists.
- **Concurrency uses the async feature with runtime-agnostic primitives.**
  <!-- PLACEHOLDER: name the module that owns those primitives, so nobody reaches for a runtime-specific one. -->
- **Generic type parameters in preference to `dyn`-prefixed trait objects**, to keep allocations off the heap.
- **Short functions are inlined.**
- **Internal types are not exposed across the crate boundary.**
  <!-- PLACEHOLDER: list the exceptions — the handful of types that are deliberately public. -->
- **A data flow is constructed with the object that owns it.**
  An object that intercepts, sends or receives a flow builds the whole thing — queues, background tasks and all — in its own constructor, and returns it as a tuple.
  Half-built objects needing a second call are the source of most lifetime bugs here.
- **Gating with `#[cfg(...)]` applies to imports, types, fields and functions**, never to statements inside a function body.
- **Test code lives in `tests/`, mirroring the `src/` structure**, and never inside the sources.
- **Linted with `clippy` and formatted with `rustfmt`**, configured in `.clippy.toml` and `.rustfmt.toml`.
- **Sources, binaries, benches and examples are all linted, tested and documented**, in every feature configuration the project supports.
  <!-- PLACEHOLDER: list those configurations, because "all features" and "default features" are different test runs and both have to pass. -->

### If this project is performance-sensitive

<!--
  DELETE THIS SUB-SECTION unless allocation and copying actually matter here.
  These rules cost real readability, and they are only worth paying for in a hot path.
-->

- **Avoid copies.**
  Data is represented as views over pre-allocated pooled buffers rather than moved between owners.
- **Avoid runtime allocation generally**: cloning, copying, and heap types such as `Box` and `Vec`.
- **Avoid locking, including around critical sections.**
  Prefer atomics and lock-free structures, then `RwLock`, and only then `Mutex`.
- **Prefer simple synchronization to channels**: shared ownership plus direct calls for data transfer, lock-free queues for event processing.

## Go

<!-- DELETE THIS SECTION if the project has no Go. -->

- **Standard idioms, no house dialect.**
- **Linted with `staticcheck`.**

## Shell

<!-- DELETE THIS SECTION if the project has no shell scripts. -->

There are no shell scripts here yet, so there is no `.shellcheckrc` either — see *No config for a language nobody writes* below.
When the first script lands, in [`../.github/scripts/`](../.github/scripts/) or anywhere else, create `.shellcheckrc` at the repository root containing:

```text
shell=bash
enable=all
```

- **`shell=bash`** — every script is checked as bash, whatever its shebang says or fails to say.
  One dialect decision for the project, rather than a per-file accident.
- **`enable=all`** — the optional checks run as well as the default set.
  Those are the ones that catch quiet failures rather than syntax errors: unhandled `case` branches, masked exit codes, `set -e` suppressed by a function call, `which` instead of `command -v`, unbraced and unquoted variables.
- **Expect `require-double-brackets` to fire.**
  `enable=all` turns it on under bash, and it asks for `[[ ]]` over `[ ]` everywhere.
  Intended, but it is the largest diff on a script written before the config existed.
- **Expect `check-unassigned-uppercase` on variables the CI runner injects**, such as `$GITHUB_SHA`.
  Those are assigned, just not in the file.
- **Silence a check per file with `# shellcheck disable=SCxxxx`, and the reason beside it.**
  A bare `disable` is indistinguishable from someone who did not read the warning.
  A check that is wrong project-wide goes off in `.shellcheckrc`, not in every file that trips it.
- **A script that grows past what `shellcheck` can reason about should have been Python** — see [`automation-scripts.md`](automation-scripts.md).

## Dockerfiles

<!-- DELETE THIS SECTION if the project has no containers. -->

- **Standard rules, no house dialect.**
- **Linted with `hadolint`**, configured in `.hadolint.yaml`.

## Markdown

- **One sentence per line, no hard wrapping.**
- **Linted with `markdownlint` and `verify_memory.py`.**
  The full rule set and the reasoning behind it are in [`dos-and-donts.md`](dos-and-donts.md).

## GitHub Actions

<!-- DELETE THIS SECTION if the project has no CI. -->

The worked example is [`../.github/workflows/lint.yaml`](../.github/workflows/lint.yaml), which lints this knowledge base.

- **Run on every branch.**
  A branch filter is how a workflow quietly stops running for whoever needed it most.
- **Scope with `paths` instead.**
  A workflow that cannot fail on a change should not run on it.
  Include the workflow's own file, or edits to it go untested.
- **Declare `concurrency` explicitly**, keyed on the workflow and the ref.
  Cancel superseded runs on side branches; leave the default branch alone, where a cancelled run leaves an uninterpretable gap.
- **`runs-on: ubuntu-latest`** for anything platform-independent.
  Use another runner only where the job genuinely depends on the platform, and say so in the step name.
- **Declare `permissions`**, starting from `contents: read` and adding a scope only when a step needs it.
- **End every step name with a relevant emoji.**
  The log view is a wall of similar names, and the emoji is what makes the failed one findable.
- **A `run:` block holds one short command, with `shell: bash` stated.**
  Anything longer than about three lines goes in [`../.github/scripts/`](../.github/scripts/) — inline YAML shell cannot be linted, run locally, or tested.
- **Pin actions to a major tag** (`@v4`), which gets security fixes without a bump.
  Pin exactly only where a minor release has broken this project before, and say which in a comment.
- **One job per language**, each with its own `paths` scope, so a change to one does not wait on a toolchain it cannot affect.

When CI grows past linting — build matrices, release pipelines, scheduled jobs, anything with secrets — it has earned a `ci.md` of its own.
The criteria are in [`README.md`](README.md).

## Linters

Every language in the project gets a row.
A language with no row is a language with no enforcement, which means the rules above are advisory for it.

| Language | Tool | Config | Command |
|---|---|---|---|
| Python | `ruff` | [`scripts/ruff.toml`](scripts/ruff.toml), plus one at the project's package root | `ruff check --config memory/scripts/ruff.toml memory/scripts/` |
| Markdown | `markdownlint`, `verify_memory.py` | [`../.markdownlint.jsonc`](../.markdownlint.jsonc) | `python memory/scripts/verify_memory.py --strict` |
| Rust | `clippy`, `rustfmt` | `.clippy.toml`, `.rustfmt.toml` | <!-- PLACEHOLDER: the invocation, with the feature flags --> |
| Go | `staticcheck` | — | <!-- PLACEHOLDER --> |
| Shell | `shellcheck` | `.shellcheckrc`, created with the first script | `shellcheck .github/scripts/*.sh` |
| Dockerfile | `hadolint` | `.hadolint.yaml` | <!-- PLACEHOLDER --> |
| GitHub Actions | `actionlint` | — | <!-- PLACEHOLDER: worth adding once there is more than one workflow --> |

<!-- DELETE the rows for languages this project does not use, and put every surviving command in `commands.md` as well, because that is where an agent looks for something to run. -->

### No config for a language nobody writes

**A linter config is committed in the same commit as the first file it lints, and not before.**

A `.shellcheckrc` with no shell scripts has never run and cannot fail, so it is untrustworthy when the first real script arrives under it.
It is a stub — see [`README.md`](README.md) — but one that looks like infrastructure, so nobody deletes it.
The same goes for a CI job scanning an empty directory.

Rules for a language may be written here **before** the language arrives, because a guideline is read as advice.
A config and a CI job are enforcement, and enforcement with nothing to enforce is theatre.

## Enforcing this — the worked example

[`scripts/`](scripts/) is linted by the rules above, and is the demonstration that they hold on real code rather than only in this document.

```bash
ruff check --config memory/scripts/ruff.toml memory/scripts/
```

[`scripts/ruff.toml`](scripts/ruff.toml) selects rules that map to the guidelines above rather than a generic preset: `PLR2004` is "named constants", `PLC0415` is "imports at the top", `ANN` is "type hints", `I` is import ordering.
Each is commented with the guideline it enforces.

That mapping is the point.
Linting the first version of `verify_memory.py` failed on three magic numbers, which became `MEMORY_DOC_DEPTH`, `KEYWORDS_HEADER_LINES` and `MAX_CONSECUTIVE_BLANKS`.
A guideline that cannot catch its author is not being enforced.

The same commands run in CI, in [`../.github/workflows/lint.yaml`](../.github/workflows/lint.yaml).
CI runs what you can run locally and nothing extra, or a failure cannot be reproduced by the person it lands on.

**Adding a language means adding all four things at once**: the rules section above, a row in the linter table, the command in [`commands.md`](commands.md), and a job in the lint workflow.
Three out of four is a rule nobody runs.
