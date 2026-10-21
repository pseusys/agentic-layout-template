# Coding guidelines

*keywords:* style, lint, format, ruff, clippy, rustfmt, staticcheck, shellcheck, hadolint, flutter_lints, dart format, prettier, c, c++, meson, gcc, clang-format, clang-tidy, yamllint, jsonlint, yaml, json, make, imports, type hints, docstrings, magic numbers, line length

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

  WHERE A LINTER IS CHOSEN BUT NOT YET WIRED UP, say so in the bullet and mark that language `not yet enforced` in the linter table.
-->

## When these rules and the code disagree

**Every conflict between a rule here and the repository as it stands is regulated one of two ways: an exception is written into this file, or the code is fixed.**
Until it is regulated, a `TODO.md` item names the conflict and which of the two is intended.
An unregulated conflict teaches the next reader that this whole file is advisory.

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
  Every formatter here has the width 1000: `ruff format`, Prettier, `rustfmt`, `dart format` and `clang-format`.
  Each one joins a construct into one line when it fits; all but `clang-format` do this also when the construct has a trailing comma.
- **No `TODO`, `FIXME`, `XXX` or `HACK` comments.**
  Open work goes to [`../TODO.md`](../TODO.md), with What / How / Why.
  Ruff (`FIX`) enforces this for Python; no linter enforces it for the other languages.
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
- **`pathlib.Path` for all filesystem access, never `os.path` or a bare `open()` on a string path.**
  A `Path` composes with `/` instead of nested `join()` calls, and its methods (`.exists()`, `.open()`, `.iterdir()`, `.read_text()`) read as an operation on the path rather than a free function that happens to take one as an argument.
  Enforced by ruff's `PTH` rules wherever this project uses ruff; add an equivalent plugin (e.g. `flake8-use-pathlib`) if its own code uses a different linter.
- **Docstrings use the Google convention, and their first line is a command** ("Return the ...", not "The ...").
  A one-line docstring is enough.
  A longer docstring documents what the function returns, yields and raises.
- **No limit on the size or complexity of a function.**
  The ruff rules for these limits (`C90` and the `too-many-*` rules) are off.
- **Linted and formatted with `ruff`**, unless the project's own code already has an established Python toolchain that predates this scaffold.
  [`scripts/ruff.toml`](scripts/ruff.toml) governs only `memory/scripts/` and is independent of whatever lints the project's own code — the two are allowed to differ, and using `ruff` for the automation scripts here does not require switching the project's own code onto it too.
  When the project's own code also uses `ruff`, keep one config for both — see *Where a linter config lives* below.
  The formatter has no rules of its own, only options.
  The config sets the width 1000 and turns off the magic trailing comma, so that the formatter joins a construct into one line when it fits.
  <!-- PLACEHOLDER: name the project's actual Python linter(s) and config, if not ruff -- e.g. `flake8`+`black`+`mypy --strict`, and where each config file lives. -->

## Dart / Flutter

<!-- DELETE THIS SECTION if the project has no Dart or Flutter. -->

- **A package that imports Flutter is linted with `flutter_lints`; a pure-Dart package that does not is linted with `lints/recommended` instead**, so it is not forced to depend on Flutter just for its lint rules.
  <!-- PLACEHOLDER: name each package and which of the two it uses. -->
- **A pub workspace resolves dependencies once for every member package.**
  Running `flutter pub get`/`dart pub get` from any one member is enough for the whole workspace.
  <!-- DELETE this bullet if the project is a single package, not a pub workspace. -->
- **Type-checked by the analyzer wherever Dart's sound null-safety allows it** — there is no separate type-hint step to opt into, unlike Python.
- **Test code lives in `test/`, mirroring `lib/`.**
- **Linted with `flutter analyze` (packages that import Flutter) or `dart analyze` (packages that do not)**, configured in `analysis_options.yaml`.
  With more than one package, the shared settings sit in one `analysis_options.yaml` in their common parent directory.
  Each package's own file includes it next to its rule set: `include: [../analysis_options.yaml, package:flutter_lints/flutter.yaml]`.
- **Formatted with `dart format`**, with `page_width: 1000` under `formatter:` in the shared `analysis_options.yaml`.
  This setting needs Dart 3.7 or later.

## TypeScript and JavaScript

<!-- DELETE THIS SECTION if the project has no TypeScript or JavaScript. -->

There are no TypeScript or JavaScript files here yet, so there is no Prettier config either — see *No config for a language nobody writes* below.
When the first one is added, create `.prettierrc` at the root of that project containing:

```json
{
  "printWidth": 1000,
  "useTabs": true,
  "semi": true,
  "trailingComma": "none",
  "objectWrap": "collapse",
  "bracketSameLine": true,
  "proseWrap": "never",
  "htmlWhitespaceSensitivity": "strict"
}
```

and `.prettierignore` next to it, because Prettier reads that file only from the directory it runs in:

```text
*.md
*.yml
*.yaml
*.json
*.jsonc
```

- **Formatted with `prettier`**: TypeScript, JavaScript, HTML and CSS.
  `objectWrap` needs Prettier 3.5 or later.
- **Prettier does not format Markdown, YAML or JSON.**
  With `proseWrap: never`, Prettier joins all the lines of a paragraph into one line, which breaks one sentence per line.
  YAML and JSON are configuration, and they keep one style: indentation with spaces, which YAML requires and `useTabs` would replace in JSON.
  Markdown has its own linters, and `actionlint` lints the CI YAML; no tool checks other YAML or JSON.
- **Compiler strictness applies on top of formatting**: `strict: true`, plus whichever stricter flags this project turns on.
  Prettier only formats code, so the compiler is the only tool that finds errors in it.
  <!-- PLACEHOLDER: name tsconfig.json and any flags turned on beyond `strict`, e.g. `noImplicitOverride`, `noPropertyAccessFromIndexSignature`. -->
- Test code: <!-- PLACEHOLDER: the test runner this project uses -- Karma+Jasmine, Jest, Vitest -- and where its tests live relative to source. -->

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
  `.rustfmt.toml` sets `max_width = 1000`, the same width as the other formatters here.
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

## C and C++

<!-- DELETE THIS SECTION if the project has no C or C++. -->

There are no C or C++ files here yet, so there is no `.clang-format` or `.clang-tidy` either — see *No config for a language nobody writes* below.
When the first one is added, create both at the root of that project.
`.clang-format` is the same for the two languages:

```yaml
BasedOnStyle: LLVM
ColumnLimit: 1000
InsertBraces: true
IncludeBlocks: Regroup
IncludeCategories:
  - Regex: '^<'
    Priority: 1
  - Regex: '^"'
    Priority: 2
```

`.clang-tidy` for C:

```yaml
Checks: >
  -*,
  bugprone-*,
  cert-*,
  clang-analyzer-*,
  clang-diagnostic-*,
  -clang-diagnostic-unused-macros,
  concurrency-*,
  misc-*,
  -misc-include-cleaner,
  performance-*,
  portability-*,
  readability-*,
  -readability-identifier-length,
  -readability-function-cognitive-complexity
WarningsAsErrors: "*"
HeaderFilterRegex: ".*"
ExtraArgsBefore: ["-Wno-unknown-warning-option", "-Wno-error=unused-macros"]
```

`.clang-tidy` for C++:

```yaml
Checks: >
  -*,
  bugprone-*,
  cert-*,
  clang-analyzer-*,
  clang-diagnostic-*,
  concurrency-*,
  cppcoreguidelines-*,
  misc-*,
  -misc-include-cleaner,
  modernize-*,
  -modernize-use-trailing-return-type,
  performance-*,
  portability-*,
  readability-*,
  -readability-identifier-length,
  -readability-function-cognitive-complexity
WarningsAsErrors: "*"
HeaderFilterRegex: ".*"
ExtraArgsBefore: ["-Wno-unknown-warning-option"]
```

A project with both languages uses the C++ config with the two C additions: `-clang-diagnostic-unused-macros` in `Checks`, and `-Wno-error=unused-macros` in `ExtraArgsBefore`.

- **Built with Meson and Ninja, not CMake.**
  Use a Meson option instead of a raw compiler flag where one exists: `c_std`, `cpp_std`, `warning_level`, `werror`, `optimization`, `b_sanitize`.
- **GCC is the default compiler** (`CC=gcc CXX=g++ meson setup build`).
  Clang runs only inside `clang-tidy`.
- **The default options are `c_std=c2x`, `cpp_std=c++23`, `warning_level=everything`, `werror=true` and `buildtype=debugoptimized`.**
  The only raw flags are `-Wno-padded` for the two languages, `-Wno-c++-compat` for C and `-Wno-abi-tag` for C++.
  `-Wpadded` reports every struct that has padding, `-Wc++-compat` checks C code against C++ rules, and `-Wabi-tag` is only for a library that must keep the old C++ string ABI.
- **Dependencies are declared with `include_type: 'system'`**, so that warnings in their headers do not fail the build.
- **Generated code builds in its own static library, with `override_options : ['warning_level=0']`.**
  The strict warnings apply to the code that this project writes, not to the output of a generator.
- **Do not commit `compile_commands.json`.**
  Meson writes it to the build directory, and `clang-tidy` reads it there.
- **File extensions: `.h` and `.c` for C; `.hpp` and `.cpp` for C++, with `.hxx` for header-only generic code such as templates.**
- **Prefer one header to a header and a source file, where it applies**: small helpers and generic code, as `static inline` functions in C, and as `inline`, `constexpr` or template code in C++.
  Keep a separate source file for a binary interface (a shared library, or an ABI that is loaded with `dlopen`), and when the implementation needs dependencies that the header must not expose.
- **Include guards in C, `#pragma once` in C++.**
  A guard is named `<PROJECT>_<FILE>_H`, and its `#endif` repeats the name in a comment.
  `clang-tidy` checks each header as a file of its own, so it sees the guard macro as unused: the C config has two exceptions for this, and the GCC build still reports an unused macro in a source file.
- **Every header compiles on its own**, because it includes what it uses.
  The Meson `clang-tidy` target checks each header as a file of its own, so it finds a header that does not.
- **A source file includes its own header first**, then the `<...>` headers, then the `"..."` headers.
  `clang-format` sorts them in this order.
- **Internal linkage for everything that is not declared in a header**: `static` in C, an anonymous namespace in C++.
- **Mark an unused parameter with `[[maybe_unused]]`**, not with `(void)name;` or `__attribute__((unused))`.
- **Initialize each C++ member where it is declared** (`std::vector<int> items{};`).
  This also satisfies `-Weffc++`.
- **A C header that C++ can include puts its declarations in an `extern "C"` block**, inside `#ifdef __cplusplus`.
- **A function that returns allocated memory names the function that frees it**, in its documentation comment.
- **Do not write a trailing comma in a braced list that fits on one line.**
  `clang-format` keeps a braced list with a trailing comma on many lines, unlike the other formatters here.
- **Formatted with `clang-format` and linted with `clang-tidy`, through the Meson targets**: `ninja -C build clang-format-check` and `ninja -C build clang-tidy`.
  `ninja -C build clang-format` and `ninja -C build clang-tidy-fix` apply the fixes.
  Meson 1.3 does not accept these targets in `meson compile`.
  Meson creates them at setup time, and only when the config file exists, so run `meson setup --reconfigure build` after you add one.
  They check the files that git tracks; list other files to skip in `.clang-format-ignore` and `.clang-tidy-ignore`.
- **`ExtraArgsBefore` in `.clang-tidy` turns off `-Wunknown-warning-option`.**
  `warning_level=everything` gives GCC flags that Clang does not know, and `clang-tidy` reads them from the compile commands.
  `ExtraArgs` does not work for this: for a header, `clang-tidy` reads the flag as a file name.
- **`misc-include-cleaner` is off**, because it requires a direct include for each name, and umbrella headers such as `<glib.h>` make that impossible.
  `readability-function-cognitive-complexity` is off for the same reason as the Python complexity limits, `readability-identifier-length` because a short name is clear in a short scope, and `modernize-use-trailing-return-type` because it requires `auto f() -> int` for every function.
  `readability-magic-numbers` stays on, because it enforces "named constants".
- **Tests run with `meson test -C build`.**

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

- **Linted with `shellcheck`.**
  A script that grows past what `shellcheck` can reason about should have been Python — see [`automation-scripts.md`](automation-scripts.md).

## Makefiles

<!-- DELETE THIS SECTION if the project has no command-line entry points. -->

- **Each project and subproject exposes its CLI as a `Makefile`** — a shortener for the commands actually run, not a build system.
  Prefer it to a directory of short shell scripts, and reach a subproject's targets from the root with `make -C <dir> <target>`.
- **`help` is the default goal**, and lists every target a user is meant to invoke.
- **Recipes are bash**, with `SHELL`, `.SHELLFLAGS`, `.ONESHELL:` and `.DEFAULT_GOAL := help` set at the top of the file.
  Primitive scripting inside a recipe is fine; past that it belongs in a script the target calls — see [`automation-scripts.md`](automation-scripts.md).
- **Constants at the top of the file**, above the first target.
  The overridable ones are the arguments: `make bump-version VERSION=1.2.3`.
- **Every target is multiline, and its first line is `@` followed by a short comment** saying what the target does.
- **Every CLI-only target is `.PHONY`**, declared on the line after its recipe.
- **Linted with `checkmake`.**

```makefile
VERSION := 0.0.1

bump-version:
	@ # Set the version everywhere it is written down
	bash bump-version.sh -v $(VERSION)
.PHONY: bump-version
```

## Dockerfiles

<!-- DELETE THIS SECTION if the project has no containers. -->

There are no Dockerfiles here yet, so there is no `.hadolint.yaml` either — see *No config for a language nobody writes* below.
When the first one lands, create `.hadolint.yaml` at the repository root containing:

```text
ignored:
  - DL3007  # Docker image tag pins — eval images, not production
  - DL3008  # apt-get version pins — eval images, not production
  - DL3013  # pip version pins — eval images
```

- **Linted with `hadolint`.**

## Markdown

- **One sentence per line, no hard wrapping.**
- **Linted with `markdownlint` and `verify_memory.py`.**
  The full rule set and the reasoning behind it are in [`dos-and-donts.md`](dos-and-donts.md).

## YAML and JSON

YAML and JSON here are configuration: the CI workflows and the linter configs.
Prettier does not format them — see *TypeScript and JavaScript* above.

- **Indent with spaces.**
  YAML requires spaces, and JSON uses the same style.
  `yamllint` enforces this for YAML; no linter enforces it for JSON.
- **YAML is linted with `yamllint`**, configured in [`../.yamllint.yaml`](../.yamllint.yaml).
  It checks syntax and layout, and `actionlint` checks what a workflow means, so the two run together on the workflows.
  The config changes the three default rules that clash with workflows: `document-start` is off, `truthy` does not check keys (the trigger key `on:`), and `line-length` allows 1000.
- **JSON is linted with `jsonlint`** from the npm package `@prantlf/jsonlint`, configured in [`../.jsonlintrc.yaml`](../.jsonlintrc.yaml): syntax, comments and duplicate keys.
  It does not look for its config in a parent directory, so run it from the repository root.
  Its format check (`--check`) puts each object member on its own line, which is against "join when it fits", so the config does not turn it on.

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
- **Two or three consecutive steps repeated across workflows become a composite action**, written at `.github/actions/<name>/action.yml` and used as `./.github/actions/<name>`.
  Copies drift, and the one that drifts is the copy nobody is looking at.
- **Pin actions to a major tag** (`@v4`), which gets security fixes without a bump.
  Pin exactly only where a minor release has broken this project before, and say which in a comment.
- **One job per language**, each with its own `paths` scope, so a change to one does not wait on a toolchain it cannot affect.
- **Cache whatever is reusable between runs** — toolchains, dependency trees, build outputs.
  Key it on a hash of whatever determines the contents (`hashFiles('**/*.lock')`) so it invalidates itself; a fixed key is a stale cache nobody notices, which is worse than none.
- **Linted with `actionlint`**, configured in [`../.github/actionlint.yaml`](../.github/actionlint.yaml).
  It also runs `shellcheck` over every `run:` block, which is the other reason a `run:` longer than a command belongs in [`../.github/scripts/`](../.github/scripts/).
  `yamllint` also lints the workflows, for syntax and layout — see *YAML and JSON* above.

When CI grows past linting — build matrices, release pipelines, scheduled jobs, anything with secrets — it has earned a `ci.md` of its own.
The criteria are in [`README.md`](README.md).

## Linters

Every language in the project gets a row.
A language with no row is a language with no enforcement, which means the rules above are advisory for it.

A row is `enforced` only when the config exists *and* CI runs it; anything else is `not yet enforced`, naming the `TODO.md` item that will change that.

| Language | Tool | Config | Command | Status |
| --- | --- | --- | --- | --- |
| Python | `ruff` (check and format) | [`scripts/ruff.toml`](scripts/ruff.toml), or one config shared by all Python projects | `ruff check --config memory/scripts/ruff.toml memory/scripts/` and `ruff format --check --config memory/scripts/ruff.toml memory/scripts/` | enforced (CI) |
| Dart/Flutter | `flutter_lints` or `lints/recommended`, `dart format` | `analysis_options.yaml`, shared from the parent directory | <!-- PLACEHOLDER: `flutter analyze` / `dart analyze` and `dart format --set-exit-if-changed .`, from each package's directory --> | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| TypeScript/JavaScript | `prettier` | `.prettierrc`, `.prettierignore`, created with the first file | `npx prettier --check .` | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| Markdown | `markdownlint`, `verify_memory.py` | [`../.markdownlint.jsonc`](../.markdownlint.jsonc) | `python memory/scripts/verify_memory.py --strict` | enforced (CI) |
| Rust | `clippy`, `rustfmt` | `.clippy.toml`, `.rustfmt.toml` | <!-- PLACEHOLDER: the invocation, with the feature flags --> | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| C/C++ | `clang-format`, `clang-tidy` | `.clang-format`, `.clang-tidy`, created with the first file | `ninja -C build clang-format-check` and `ninja -C build clang-tidy` | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| Go | `staticcheck` | — | <!-- PLACEHOLDER --> | <!-- PLACEHOLDER --> |
| Shell | `shellcheck` | `.shellcheckrc`, created with the first script | `shellcheck .github/scripts/*.sh` | not yet enforced — no scripts here yet |
| Makefile | `checkmake` | `checkmake.ini`, auto-discovered | `checkmake Makefile` | not yet enforced — no Makefile here yet |
| Dockerfile | `hadolint` | `.hadolint.yaml` | <!-- PLACEHOLDER --> | not yet enforced — no Dockerfile here yet |
| YAML | `yamllint` | [`../.yamllint.yaml`](../.yamllint.yaml) | `yamllint --strict .` | enforced (CI) |
| JSON | `jsonlint` (`@prantlf/jsonlint`) | [`../.jsonlintrc.yaml`](../.jsonlintrc.yaml) | `npx @prantlf/jsonlint@16` | enforced (CI) |
| GitHub Actions | `actionlint` | [`../.github/actionlint.yaml`](../.github/actionlint.yaml) | `actionlint` | enforced (CI) |

<!-- DELETE the rows for languages this project does not use, and put every surviving command in `commands.md` as well, because that is where an agent looks for something to run. -->

### Where a linter config lives

**A linter config sits at the root of the project whose language it lints.**
When several projects use the same language, keep one config for all of them: in their common parent directory, or in one of the projects.
The other projects reference it, so that a change is made in one place.

- `ruff`, Prettier, `rustfmt`, `clang-format`, `clang-tidy`, `shellcheck`, `yamllint` and the Dart analyzer find a config in a parent directory by themselves.
- A config in another project needs an explicit reference: `extend = "<path>"` in a `ruff.toml`, `extends` in a `tsconfig.json`, and `include:` in an `analysis_options.yaml`.

### No config for a language nobody writes

**A linter config is committed in the same commit as the first file it lints, and not before.**

Rules for a language may be written here **before** the language arrives, because a guideline is read as advice.
A config and a CI job are enforcement, and enforcement with nothing to enforce is theatre.

**The exception is a repository that predates this layout**, where a language arrived long before the rule and so starts out with rules and no tooling.
Do not backfill a config speculatively: mark the language `not yet enforced` above and open its `TODO.md` item, as with any other conflict between these rules and the code.

## Enforcing this — the worked example

[`scripts/`](scripts/) is linted by the rules above, and is the demonstration that they hold on real code rather than only in this document.

```bash
ruff check --config memory/scripts/ruff.toml memory/scripts/
ruff format --check --config memory/scripts/ruff.toml memory/scripts/
```

[`scripts/ruff.toml`](scripts/ruff.toml) turns on almost every ruff rule group, and gives the reason for each rule that it turns off.
Some of the rules enforce the guidelines above directly: `magic-value-comparison` (`PLR2004`) is "named constants", `import-outside-top-level` (`PLC0415`) is "imports at the top", `PTH` is "pathlib over os.path", `ANN` is "type hints", `I` is import ordering, `FIX` is "no `TODO` comments", and `D` with `DOC` is the docstring convention.

The same commands run in CI, in [`../.github/workflows/lint.yaml`](../.github/workflows/lint.yaml).
CI runs what you can run locally and nothing extra, or a failure cannot be reproduced by the person it lands on.

**Adding a language means adding all four things at once**: the rules section above, a row in the linter table, the command in [`commands.md`](commands.md), and a job in the lint workflow.
Three out of four is a rule nobody runs.
