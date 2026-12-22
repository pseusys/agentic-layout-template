# Coding guidelines

*keywords:* style, lint, format, cross-platform, portable, platforms, PLATFORM:, port, linux, macos, windows, arm64, x86-64, browser, terminal, encoding, setup-python, setup-node, runner image, ascii, console output, UnicodeEncodeError, cp1252, code in a string, embed, include_str, go:embed, importlib.resources, #embed, sql, sqlfluff, gosec, long jobs, checkpoint, resume, autosave, heartbeat, supervisor, partial file, smoke run, python -u, queue runner, tests, mock, patch, monkeypatch, behavior change, random seed, real size, bug rules first, dockerignore, ruff, clippy, rustfmt, staticcheck, shellcheck, shfmt, hadolint, docker compose, flutter_lints, dart format, biome, c, c++, meson, gcc, clang-format, clang-tidy, java, spotless, error prone, kotlin, ktlint, detekt, gradle, c#, csharpier, dotnet, notebooks, nbstripout, gofmt, glsl, glslang, vhdl, ghdl, ros, sanitizers, qt, nasm, nasmfmt, assembly, latex, latexmk, chktex, latexindent, biblatex, yaml, json, toml, taplo, typos, spelling, mypy, golangci-lint, godox, mnd, zizmor, gitleaks, codeql, buf, protobuf, meson format, scope functions, make, imports, type hints, docstrings, magic numbers, line length

This file says how to write code here, for each language.
The workflow rules (what to edit, when to make an abstraction, what to run again) are in [`dos-and-donts.md`](dos-and-donts.md); this file is about the code itself.

<!--
  HOW TO USE THIS FILE:
  the "Everywhere" section holds the rules that do not depend on the language, and it is almost ready as it is.
  Below it, DELETE THE SECTIONS FOR THE LANGUAGES THAT THIS PROJECT DOES NOT USE, and add a section for each missing language that it uses.
  People read a guideline for an unused language once, and then they think that the whole file is only a wish list.

  THE FORMAT — KEEP IT THE SAME IN ALL SECTIONS: each section is a bullet list.
  Each bullet starts with the rule as a bold imperative, and the reason follows on indented lines below it.
  A rule that needs no reason is a bullet with only the bold part; that is normal, and it is better than extra text.
  Write one sentence per line, as everywhere in this repository.
  Prose goes above the list as an introduction, not between the bullets.

  EACH LANGUAGE SECTION MUST GIVE THREE THINGS: the rules, the linter that enforces them, and the config file that holds the settings of the linter.
  A rule without a linter stays in use for approximately one month.
  Where no linter can check a rule, say so in the rule, so that nobody thinks that the tools cover it.

  WHERE YOU CHOSE A LINTER BUT DID NOT CONNECT IT YET, say so in the bullet.
  Also mark that language as `not yet enforced` in the linter table.
-->

## When these rules and the code disagree

**Settle each conflict between a rule and the current repository in one of two ways: write an exception here, or fix the code.**
Until it is settled, a `TODO.md` item names the conflict and the way that you intend to settle it.
If a conflict stays open, the next reader thinks that this whole file is only advice.

**When you add a linter to code that already exists, first enforce only the rules that find bugs.**
For ruff, these are `F`, `E9`, `PLE` and `B`.
List each deferred rule in the config, with its number of findings, and open a `TODO.md` item for the next group.
*Because:* on old code, the full rule set of ruff gave approximately 2,800 findings, almost all of them type hints and whitespace.
A linter that fails on every run teaches people to ignore it.
The bug rules alone found two hidden crashes, for example a call to a function that the file never imported.

## Everywhere

- **Write portable code, and mark each part that depends on a platform** — see *Platforms* below.
- **Do not generate anything that is not used.**
  No functions, constants, variables, types or traits that nothing calls.
- **A comment describes the code, never how the code came to exist.**
  No notes about the generation process, no "updated to handle X", and no changelog in a docstring.
  The history goes in [`../CHANGELOG.md`](../CHANGELOG.md), and the reasons go in `memory/`.
- **Comments and docstrings are in STE**, as all other text — see [`dos-and-donts.md`](dos-and-donts.md).
  `check_ste.py` checks the comments and docstrings of Python files, and the comments of TOML, YAML and JSONC files.
- **One documentation comment for each file, each type and each function.**
  Not one for each line, and it points to `memory/` for the reason.
- **No backward-compatibility code and no migration code**, unless somebody asks for it.
  Delete the old path in the same commit as the new path.
- **Named constants, not magic numbers.**
  A literal value in a comparison, or a literal value that occurs twice, is a constant that does not have a name yet.
- **Imports at the top of the file, never inside other code.**
  Import single names, not modules, and use the names directly, not through the full module path.
- **Import code; do not start it as a process.**
  When a file in this project needs another file, import it.
  Do not start it from a shell, do not execute it again, and do not read its output.
- **Long lines are better than broken lines**, wherever the linter does not require something else.
  Markdown is the exception, with one sentence per line — see [`dos-and-donts.md`](dos-and-donts.md).
  Every formatter here has the width 1000: `ruff format`, `rustfmt`, `dart format`, `clang-format`, `taplo` and `meson format`.
  Biome has the width 320, because that is its maximum.
  Each one joins a construct into one line when it fits.
  `ruff format`, Biome, `rustfmt`, `dart format` and `taplo` also do this when the construct has a trailing comma.
- **No `TODO`, `FIXME`, `XXX` or `HACK` comments.**
  Open work goes to [`../TODO.md`](../TODO.md), with What / How / Why.
  Ruff (`FIX`) enforces this for Python, detekt (`ForbiddenComment`) for Kotlin, and `golangci-lint` (`godox`) for Go.
  No linter enforces it for the other languages.
- **Spelling is checked with `typos` in every file**, also in names, commands and file names.
  A false finding goes in `_typos.toml` at the root of the repository, which you create with the first false finding.
- **Command-line output is printable ASCII and line breaks**, unless the project agrees on a different standard and writes it here.
  This covers messages, help text, progress lines and logs.
  A program escapes each other character in the text that it echoes from its input, for example a file name: `\xfcber.md`.
  *Because:* a Unicode arrow in a progress line crashed a download with `UnicodeEncodeError` on a cp1252 console, after 189 MB had arrived.
  Servers, containers and CI runners often have no UTF-8 locale either.
  For `scripts/`, [`scripts/tests/test_ascii_output.py`](scripts/tests/test_ascii_output.py) enforces it: the source is ASCII, and a run on an ASCII console does not crash.
- **Never write code inside a string** — see *Code in its own file* below.
- **Each long job can stop and resume** — see *Long jobs: save, stop, resume* below.
- **A test checks the current behavior through real inputs** — see *Tests* below.

## Platforms

**Write portable code, and support only the platforms that a test runs on.**
A platform is an OS and a CPU architecture: Linux, macOS and Windows, on x86-64 and arm64.
For an app that its users run themselves, the platforms also include their terminals, browsers, screens, input devices and hardware, where these apply.
Write the target platforms in *What this is* in [`../AGENTS.md`](../AGENTS.md), before the first code that depends on a platform.

- **Use the portable API of the language** for paths, processes, line endings and text encodings, not a shell command or a fixed path separator.
  Give each read and each write of a text file an explicit encoding, `UTF-8`.
  Ruff finds a Python file operation without an encoding (`unspecified-encoding`, `PLW1514`).
- **Choose a dependency only when it has builds for each target platform**, or a portable fallback.
- **Do not write code for a platform that no test runs on.**
  For example, while the tests run only on one OS, do not write the branch for another OS.
  Code that nobody ran is not support: it looks finished, and it fails on its first real use.
- **Mark each place that depends on a platform** with a comment that starts with `PLATFORM:`, and name the platform and the assumption.
  Then `grep -rn "PLATFORM:"` lists each place that a port must change.
  Where you can, put such code in one module, and choose the variant in one place.
  The comment states a fact about the code, so it is not a `TODO` comment.
  The open work is in the `TODO.md` item of the port.
- **Find these places when you design the code, not when you port it.**
  A place that nobody marked costs a search of the whole code base later.
- **Give each port to a new target platform its own `TODO.md` item.**
  The item lists the `PLATFORM:` places, and the test that will prove the port: a CI runner, a device or a browser.
- **The worked example**: CI runs the tests of `scripts/` on Linux, macOS and Windows.
  `macos-latest` is arm64, so the run covers two architectures.

## Code in its own file

**Never write code inside a string.**
SQL, shell, HTML, CSS, JavaScript, shaders and templates each go in their own file, with the extension of their language.
A program that writes a file, for example a config, an environment file or a fixture, copies a template file.
No linter, formatter or type checker reads code inside a string, so its errors occur only at run time.

The rule covers the code that works as part of the project.
Examples in the docs and in comments stay where they are.

- **Put the file in a small directory next to the code that uses it.**
  Name the directory for its role or its language: `sql/`, `templates/`, `shaders/`, `scripts/`.
  One file holds one query, one template or one script.
- **Lint each such file with the tools of its language.**
  The first file of a new language needs the four parts of *A new language* in *Enforcement* below.
  The parts are the rules, a row in the linter table, the command and a CI job.
- **A reasonably short command line can stay inline**: in a `run:` step, a `RUN` instruction or a Makefile recipe.
  Their linters check it: `actionlint` and `hadolint` run `shellcheck` on it.
  A program starts a command with a list of arguments (`run(["git", "status"])`), never with a string for a shell.
- **The program reads the file at run time, or the build embeds it**, as the table below shows.
- **Ruff, golangci-lint and the .NET analyzers find some of these strings; for the other languages, the reviewer checks this rule.**
  Ruff: `S602`, `S604` and `S605` find a shell command in a string, and `S608` finds SQL that the code builds from strings.
  golangci-lint: `gosec` finds SQL built with `+` (`G202`), or built with `fmt.Sprintf` from outside input (`G201`).
  .NET: `CA2100` reports a SQL command text that the code builds from a string argument.
  No tool finds a constant query, template or script inside a string.

| Language | How the code gets the file |
| --- | --- |
| Python | `files(__package__) / "sql" / "query.sql"`, then `.read_text()`, with `files` from `importlib.resources`; it also works in an installed wheel |
| Rust | `include_str!("sql/query.sql")`: the compiler embeds the file |
| Go | `//go:embed sql/query.sql` on a `string` variable, or `//go:embed sql` on an `embed.FS` |
| C | `#embed "sql/query.sql"` in the initializer of a `char` array (C23, from GCC 15) |
| C++ | `#embed` from C++26 (`cpp_std=c++26`); in C++23 it is an extension, which `-Wpedantic` with `werror` rejects |
| Java and Kotlin | a file in `src/main/resources/`, read with `getResourceAsStream`; the build puts it in the JAR |
| C# | `<EmbeddedResource Include="Sql/*.sql" />` in the project file, read with `GetManifestResourceStream` |
| Dart and Flutter | Flutter: an `assets:` entry in `pubspec.yaml`, read with `rootBundle.loadString`; pure Dart: `Isolate.resolvePackageUri` gives the path of a file in the package |
| TypeScript and JavaScript | Node: `readFile(new URL("./sql/query.sql", import.meta.url), "utf8")`; a Vite build: `import query from "./sql/query.sql?raw"` |
| Shell | the script gives the file to its tool: `psql -f sql/query.sql`, `python3 scripts/step.py`; no heredoc with the code of another language |
| GitHub Actions | `run: .github/scripts/<name>.sh`, or a composite action — see *GitHub Actions* below |
| Dockerfile | `COPY` the script, then `RUN` it — see *Dockerfiles* below |
| Makefile | the recipe calls the script — see *Makefiles* below |

## Long jobs: save, stop, resume

A job is long when a restart from the start loses more than approximately ten minutes of work.
For example: a training run, the download of a data set, a batch conversion, or a long evaluation.
**Each long job can stop at any moment, and the next run continues from where it stopped.**
*Because:* a GPU error once hung a training run.
The process logged the error and did not exit, and only a heartbeat showed that it had stopped.

- **Save the state at a fixed interval and at each natural boundary**: every few minutes, and after each epoch, file, page or batch.
  Write the state to a temporary file, then rename it over the old file.
  Then a crash during the save keeps the last good state.
- **Write each output under a temporary name, and rename it when it is complete**: first `<name>.partial`, then `<name>`.
  Write the file that marks the job as finished last, after all other outputs.
  *Because:* a queue runner stops a job when its declared output file appears.
  One job wrote that file ten minutes before its end, so the runner killed 2 of its 3 seeds.
  The report then dropped one method without a sign, and the margin that it quoted grew from +1.98 to +3.56 points.
- **Before a long job, run the same command on approximately 1% of the data.**
  The smoke run uses the real data and the real code, and it fails in about a minute when something is wrong.
  *Because:* three full launches failed, each after 13 minutes, on a crash that a smoke run shows at the first batch.
- **Start a long Python job with `python -u`**, so that its log gets each line when the job writes it.
  Python keeps output to a file in a buffer, and a progress bar that writes no line break stays there.
  *Because:* a redirected log stayed at `0%` while the job ran normally, and the wrong diagnosis cost ten minutes.
- **Run a sequence of long jobs through one committed queue runner**, not through a copied launcher script for each sequence.
  The runner retries a job that failed, and it skips a job whose outputs exist.
  Its `--list` flag prints the real order of the jobs: read it before you start the queue.
  Each queue has a test that runs the command of each job with `--help`, so that the parser of the job checks each flag.
  Chain commands with `&&`, never with `;`, so that the chain stops at the first failure.
  *Because:* each incident with a launcher came from eight hand-made copies of one launcher.
  Also, a job used three attempts on an argument choice that its parser did not accept.
  The tests of its queue did not check that choice.
- **Stop cleanly on a signal**: on `SIGINT` or `SIGTERM`, save the state and exit.
  `docker stop` and `systemctl stop` send `SIGTERM`, and they kill the process when it does not exit in time.
- **Resume by default**: a new run with the same config continues from the saved state.
  A flag, for example `--fresh`, deletes the saved state first.
- **The saved state holds a fingerprint of the run**: the config, the seed, and a hash or a summary of the input data.
  A run with a different fingerprint refuses to resume, so that it does not continue the run of another config without a sign.
- **A job over independent items records each finished item, and a restart skips it.**
  When each item is short, this record is the whole state.
- **A test stops the job in the middle, resumes it, and compares the result with a run that did not stop.**
  Where the job is deterministic, the two results are identical.
- **A job that can hang without an exit runs under a supervisor.**
  The job touches a heartbeat file at a fixed interval.
  The supervisor restarts the job when it exits with an error, or when the heartbeat is older than a limit.
  A GPU driver or a network call can hang a process, and then no exit code comes.

## Tests

A test checks what the code does now, through the inputs and the outputs of the code.

- **Test code is in its own tree, with the same structure as the source tree.**
  A helper that only tests use is never in the sources that the tests check.
- **Test the current behavior, not the change from an earlier version.**
  Do not assert that an old behavior is gone, and do not keep an old implementation to compare with the new one.
  A test for a fixed bug gives the input that showed the bug, and it asserts the correct result.
  The history of a behavior is in git and in [`../CHANGELOG.md`](../CHANGELOG.md).
  A test of a change has no meaning after the merge, and it stays in the suite.
- **Do not patch code in a test**: no `mock.patch`, no `monkeypatch.setattr`, no `jest.mock`, and no other replacement of a function, a class or a module.
  Give the code real inputs: arguments, files in a temporary directory, and the environment of a subprocess.
  A patched test checks how the code calls its parts.
  So it fails after a correct refactor, and it passes when the real part is broken.
  When the code needs an outside system, for example a network service, it gets that system as an argument.
  The test then gives a small fake.
  For Python, ruff enforces this with `banned-api` (`TID251`), which bans `unittest.mock` and `pytest_mock`.
  No linter finds the `monkeypatch` fixture or a patch in another language, so the reviewer checks those.
- **Assert a guarantee of the code, not an accident of one random seed.**
  When a result depends on a random draw, assert only what the code promises for every draw.
  *Because:* three tests asserted a property of the random weights of an untrained network, and each one cost a test.
- **For each size that a test makes small, add one case at the real size.**
  A small size can be below a limit in the config, and then no test can find that limit.
  *Because:* 24 tests passed on scans of 16 beams.
  A cap of 90 beams in the model cut the input without an error, and the real scans of 450 beams crashed three launches.
- **Watch each new test fail before you trust it** — see *Evidence* in [`dos-and-donts.md`](dos-and-donts.md).

## Python

- **Concurrency uses `async`, not threads**, unless the work needs a lot of CPU time.
- **Type hints wherever the language permits them, checked with `mypy --strict`.**
  The `ANN` rules of ruff check that a hint exists, and mypy checks that it is correct.
  For the code of the project, put `strict = true` in the `[tool.mypy]` table of `pyproject.toml`.
- **`from module import name`, not `import module`**, so that a call shows the name and not the path.
  Imports from the standard library follow the same rule, and they also go at the top.
- **Constants at module level, in `UPPER_SNAKE_CASE`**, above the first function.
- **`pathlib.Path` for all file system access, never `os.path` and never `open()` on a plain string path.**
  A `Path` joins parts with `/`, not with nested `join()` calls.
  Its methods (`.exists()`, `.open()`, `.iterdir()`, `.read_text()`) are operations on the path, not separate functions that take the path as an argument.
  The `PTH` rules of ruff enforce this where this project uses ruff.
  If its own code uses a different linter, add a plugin that does the same, for example `flake8-use-pathlib`.
- **Docstrings use the Google convention, and their first line is a command** ("Return the ...", not "The ...").
  A one-line docstring is enough.
  A longer docstring documents what the function returns, yields and raises.
- **No limit on the size or the complexity of a function.**
  The ruff rules for these limits (`C90` and the `too-many-*` rules) are off.
- **Notebooks are committed without their outputs.**
  `nbstripout` removes the outputs on `git add`, through a git filter, and the working copy keeps them.
  Install it as a permanent tool (`pipx install nbstripout`), then run `nbstripout --install --attributes .gitattributes` once in each clone.
  The command adds `*.ipynb filter=nbstripout` and `*.ipynb diff=ipynb` to `.gitattributes`, and it writes the path of its Python into `.git/config`.
  That file is not committed, and a path from `pipx run` points into a temporary cache.
  A clone that did not run the command commits the outputs, so CI checks the notebooks after the checkout: `git ls-files -z '*.ipynb' | xargs -0 --no-run-if-empty nbstripout --verify`.
  The same check fails in a local working copy, and that is intentional, because the working copy keeps the outputs.
- **Linted and formatted with `ruff`**, unless the code of the project already has a Python tool set that is older than this layout.
  [`scripts/ruff.toml`](scripts/ruff.toml) applies only to `memory/scripts/`, and it is independent of the linter of the project code.
  The two configs can be different, and `ruff` for the automation scripts here does not require `ruff` for the project code.
  When the project code also uses `ruff`, keep one config for both — see *Where a linter config lives* below.
  The formatter has no rules of its own, only options.
  The config sets the width 1000 and deactivates the magic trailing comma.
  Then the formatter joins a construct into one line when it fits.
  <!-- PLACEHOLDER: if the project does not use ruff, name its Python linters and configs, and where each config file is.
  For example: `flake8`, `black` and `mypy --strict`. -->

## Dart / Flutter

<!-- DELETE THIS SECTION if the project has no Dart or Flutter. -->

- **A package that imports Flutter is linted with `flutter_lints`; a pure Dart package is linted with `lints/recommended`.**
  Then a pure Dart package does not depend on Flutter only for its lint rules.
  <!-- PLACEHOLDER: name each package and which of the two it uses. -->
- **A pub workspace resolves the dependencies once for all member packages.**
  `flutter pub get` or `dart pub get` in one member is enough for the whole workspace.
  <!-- DELETE this bullet if the project is a single package, not a pub workspace. -->
- **The analyzer checks the types wherever the sound null safety of Dart permits it**; unlike Python, there is no separate type-hint step to activate.
- **Test code is in `test/`, with the same structure as `lib/`.**
- **Linted with `flutter analyze` (packages that import Flutter) or `dart analyze` (packages that do not)**, configured in `analysis_options.yaml`.
  With more than one package, the shared settings are in one `analysis_options.yaml` in their common parent directory.
  The file of each package includes it next to its rule set: `include: [../analysis_options.yaml, package:flutter_lints/flutter.yaml]`.
- **Formatted with `dart format`**, with `page_width: 1000` under `formatter:` in the shared `analysis_options.yaml`.
  This setting needs Dart 3.7 or later.

## TypeScript and JavaScript

<!-- DELETE THIS SECTION if the project has no TypeScript or JavaScript. -->

Biome already lints the JSON and YAML files — see *YAML and JSON* below.
Its config is [`../biome.jsonc`](../biome.jsonc), at the root of the repository.
There are no TypeScript or JavaScript files here yet, so that config has no keys for them.
See *No config for a language nobody writes* below.
When the first one is added, add the `javascript` key to `biome.jsonc`, and replace its `linter` key with this one, which keeps the YAML rule:

```jsonc
  "javascript": { "formatter": { "trailingCommas": "none", "arrowParentheses": "asNeeded", "bracketSameLine": true } },
  "linter": { "rules": { "nursery": { "noDuplicateMapKeys": "error" }, "style": { "noMagicNumbers": "error", "useImportsFirst": "error" }, "performance": { "noNamespaceImport": "error" } } }
```

- **Formatted and linted with Biome**: TypeScript, JavaScript and CSS.
  The commands are the same as for JSON and YAML: `npx @biomejs/biome@2.6.8 ci .` checks, and `npx @biomejs/biome@2.6.8 check --write .` applies the fixes.
  When the project has a `package.json`, also install the same version with `npm install --save-dev --save-exact @biomejs/biome@2.6.8`, so that editors use it.
  Biome replaces both Prettier and ESLint — see [`rejected-ideas.md`](rejected-ideas.md).
- **The config activates three rules for the rules of *Everywhere***.
  They are `noMagicNumbers` for named constants, `useImportsFirst` for imports at the top, and `noNamespaceImport` for imports of single names.
  The default rules also forbid unused variables and imports, `==`, `any` and the non-null assertion `!`.
  No Biome rule forbids `TODO` comments.
- **Biome cannot do two parts of the house style.**
  The width is 320, not 1000.
  A property name has quotes only where it needs them, because Biome cannot quote all the names of an object when one name needs quotes.
- **HTML is linted, but not formatted.**
  The HTML formatter of Biome is experimental, and it needs `html.experimentalFullSupportEnabled` and `html.formatter.enabled`.
- **Compiler strictness applies in addition to Biome**: `strict: true`, and the stricter flags that this project activates.
  Biome checks only a few rules that need types, so the compiler is the tool that finds type errors.
  `forceConsistentCasingInFileNames` and `isolatedModules` are always on.
  The first flag rejects an import that works only on a file system that ignores case.
  The second flag keeps each file compilable alone, and tools that compile one file at a time, such as `ts-node`, need this.
  <!-- PLACEHOLDER: name tsconfig.json and the flags that the project activates in addition to `strict`, for example `noImplicitOverride` and `noPropertyAccessFromIndexSignature`. -->
- Test code: <!-- PLACEHOLDER: the test runner that this project uses (Karma and Jasmine, Jest, Vitest) and where its tests are, relative to the source. -->

## Rust

<!-- DELETE THIS SECTION if the project has no Rust. -->

- **Implementations are clean, short, correct and efficient**, in this order of priority.
- **Documentation comments on every file, function, trait and struct.**
- **Macros, not repeated boilerplate**, wherever a general form exists.
- **Concurrency uses the async feature with primitives that do not depend on one runtime.**
  <!-- PLACEHOLDER: name the module that owns those primitives, so that nobody uses a primitive of a specific runtime. -->
- **Generic type parameters, not trait objects with `dyn`**, so that allocations stay off the heap.
- **Short functions are inlined.**
- **Internal types do not cross the crate boundary.**
  <!-- PLACEHOLDER: list the exceptions: the few types that are public on purpose. -->
- **The object that owns a data flow also builds it.**
  An object that intercepts, sends or receives a flow builds all of it in its own constructor: queues, background tasks and all other parts.
  It returns the parts as a tuple.
  Objects that are only partly built and need a second call cause most of the lifetime bugs here.
- **`#[cfg(...)]` applies to imports, types, fields and functions**, never to statements in a function body.
- **Test code is in `tests/`, with the same structure as `src/`**, and never in the sources.
- **Linted with `clippy` and formatted with `rustfmt`**, configured in `.clippy.toml` and `.rustfmt.toml`.
  `.rustfmt.toml` sets `max_width = 1000`, the same width as the other formatters here.
- **The linters, the tests and the documentation cover all sources, binaries, benches and examples**, in each feature configuration that the project supports.
  <!-- PLACEHOLDER: list those configurations, because "all features" and "default features" are different test runs, and both must pass. -->

### If this project is sensitive to performance

<!--
  DELETE THIS SUB-SECTION unless allocation and copying are important here.
  These rules make the code more difficult to read, and they are worth that cost only in a hot path.
-->

- **Avoid copies.**
  Data is a view on buffers from a pool that is allocated in advance, and it does not move between owners.
- **Avoid allocation at run time in general**: clones, copies, and heap types such as `Box` and `Vec`.
- **Avoid locks, also around critical sections.**
  Use atomics and lock-free structures first, then `RwLock`, and only then `Mutex`.
- **Simple synchronization is better than channels**: shared ownership and direct calls for data transfer, and lock-free queues for events.

## C and C++

<!-- DELETE THIS SECTION if the project has no C or C++. -->

There are no C or C++ files here yet, so there is no `.clang-format` or `.clang-tidy`.
See *No config for a language nobody writes* below.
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
  -modernize-use-auto,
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

Also create `meson.format` next to the root `meson.build`, with this content:

```ini
max_line_length = 1000
```

- **Built with Meson and Ninja, not CMake.**
  The exception is a ROS package: the ROS build tools (`catkin`, `ament_cmake`) require CMake.
  A Qt project also builds with Meson, through its `qt6` module, which runs `moc`, `uic` and `rcc`.
  Use a Meson option, not a raw compiler flag, where an option exists: `c_std`, `cpp_std`, `warning_level`, `werror`, `optimization`, `b_sanitize`.
- **`meson.build` files are formatted with `meson format`**, from Meson 1.5.0, with the options in `meson.format`.
  `meson format --check-only --recursive --configuration meson.format` checks all of them, and `--inplace` in place of `--check-only` applies the format.
- **GCC is the default compiler** (`CC=gcc CXX=g++ meson setup build`).
  Clang runs only inside `clang-tidy`.
- **The default options are `c_std=c2x`, `cpp_std=c++23`, `warning_level=everything`, `werror=true` and `buildtype=debugoptimized`.**
  The only raw flags are `-Wno-padded` for the two languages, `-Wno-c++-compat` for C and `-Wno-abi-tag` for C++.
  `-Wpadded` reports each struct that has padding, and `-Wc++-compat` checks C code against C++ rules.
  `-Wabi-tag` is only for a library that must keep the old C++ string ABI.
- **Dependencies are declared with `include_type: 'system'`**, so that warnings in their headers do not make the build fail.
- **Generated code builds in its own static library, with `override_options : ['warning_level=0']`.**
  The strict warnings apply to the code that this project writes, not to the output of a generator.
- **Do not commit `compile_commands.json`.**
  Meson writes it to the build directory, and `clang-tidy` reads it there.
- **File extensions: `.h` and `.c` for C; `.hpp` and `.cpp` for C++; `.hxx` for generic header-only code, such as templates.**
- **One header is better than a header and a source file, where it applies**: small helpers and generic code.
  In C, write them as `static inline` functions; in C++, as `inline`, `constexpr` or template code.
  Keep a separate source file for a binary interface, such as a shared library or an ABI that `dlopen` loads.
  Also keep it when the implementation needs dependencies that the header must not show.
- **Include guards in C, `#pragma once` in C++.**
  The name of a guard is `<PROJECT>_<FILE>_H`, and its `#endif` repeats the name in a comment.
  `clang-tidy` checks each header as a separate file, so it sees the guard macro as unused.
  The C config has two exceptions for this, and the GCC build still reports an unused macro in a source file.
- **Each header compiles alone**, because it includes what it uses.
  The Meson `clang-tidy` target checks each header as a separate file, so it finds a header that does not.
- **A source file includes its own header first**, then the `<...>` headers, then the `"..."` headers.
  `clang-format` sorts them in this order.
- **Internal linkage for everything that no header declares**: `static` in C, an anonymous namespace in C++.
- **Mark an unused parameter with `[[maybe_unused]]`**, not with `(void)name;` or `__attribute__((unused))`.
- **Mark a function with the attribute that GCC suggests**: `[[gnu::pure]]`, `[[gnu::const]]`, `[[gnu::malloc]]`, `[[gnu::cold]]`, `[[gnu::format(...)]]` or `[[noreturn]]`.
  `-Wsuggest-attribute=*` is part of `warning_level=everything`, and it reports only when the optimizer runs, so it occurs in `debugoptimized` builds.
- **Explicit types in C++, not `auto`.**
  `modernize-use-auto` is off in the C++ config, because it asks for `auto`.
  No `clang-tidy` check forbids `auto`, so no linter enforces this rule.
- **Initialize each C++ member where it is declared** (`std::vector<int> items{};`).
  This also satisfies `-Weffc++`.
- **A C header that C++ can include puts its declarations in an `extern "C"` block**, inside `#ifdef __cplusplus`.
- **A function that returns allocated memory names the function that frees it**, in its documentation comment.
- **Do not write a trailing comma in a braced list that fits on one line.**
  `clang-format` keeps a braced list with a trailing comma on many lines, and the other formatters here do not.
- **Formatted with `clang-format` and linted with `clang-tidy`, through the Meson targets**: `ninja -C build clang-format-check` and `ninja -C build clang-tidy`.
  `ninja -C build clang-format` and `ninja -C build clang-tidy-fix` apply the fixes.
  Meson 1.3 does not accept these targets in `meson compile`.
  Meson creates them at setup time, and only when the config file exists, so run `meson setup --reconfigure build` after you add one.
  They check the files that git tracks; list other files to skip in `.clang-format-ignore` and `.clang-tidy-ignore`.
- **`ExtraArgsBefore` in `.clang-tidy` deactivates `-Wunknown-warning-option`.**
  `warning_level=everything` gives GCC flags that Clang does not know, and `clang-tidy` reads them from the compile commands.
  `ExtraArgs` does not work for this: for a header, `clang-tidy` reads the flag as a file name.
- **`misc-include-cleaner` is off**, because it requires a direct include for each name, and umbrella headers such as `<glib.h>` make that impossible.
  `readability-function-cognitive-complexity` is off for the same reason as the Python complexity limits.
  `readability-identifier-length` is off, because a short name is clear in a short scope.
  `modernize-use-trailing-return-type` is off, because it requires `auto f() -> int` for every function.
  `modernize-use-auto` is off because of the rule about explicit types above.
  `readability-magic-numbers` stays on, because it enforces "named constants".
- **Tests run with `meson test -C build`.**
- **Test builds use the address and undefined-behaviour sanitizers**: `meson setup build-test -Db_sanitize=address,undefined`, then `meson test -C build-test`.

## Assembly (NASM)

<!-- DELETE THIS SECTION if the project has no assembly. -->

Assembly is written for NASM and built by Meson, which supports NASM as a language.
The project adds the warnings, because `warning_level` does not apply to NASM; `werror=true` already gives `-Werror`:

```meson
project('name', 'c', 'nasm', default_options : ['warning_level=everything', 'werror=true'])
add_project_arguments('-w+all', '-w-reloc', language : 'nasm')
```

A flat binary, such as a boot sector, is a `custom_target` that calls NASM itself:

```meson
nasm = find_program('nasm')
custom_target('loader', input : 'src/loader.asm', output : 'loader.bin', command : [nasm, '-f', 'bin', '-w+all', '-w-reloc', '-Werror', '@INPUT@', '-o', '@OUTPUT@'], build_by_default : true)
```

- **NASM syntax, in `.asm` files.**
- **All warnings are errors, except the `reloc` group** (`-w+all -w-reloc`).
  The `reloc` warnings report a normal call from one object file to another, so they are only for diagnosis.
- **Each ELF object ends with `section .note.GNU-stack noalloc noexec nowrite progbits`.**
  Without it, the linker gives the program an executable stack, and it only gives a warning, so the build does not fail.
- **A file starts with `[bits N]`, then its `global` and `extern` lines.**
- **Lowercase mnemonics and registers, `0x` for hexadecimal, `UPPER_SNAKE` for `equ` constants, and a dot for a local label** (`.loop`).
- **Each global function has a comment that names its calling convention and the registers that it keeps.**
- **A comment that is longer than one line goes on full lines above the instruction.**
  `nasmfmt` moves a continuation comment to column 0, so it cannot stay in the comment column.
- **Formatted with `nasmfmt -ii 4 -ci 40`** (`go install github.com/yamnikov-oleg/nasmfmt@latest`).
  It has no check mode, so CI runs it and then `git diff --exit-code`; it does not change the machine code.

## Java

<!-- DELETE THIS SECTION if the project has no Java. -->

There are no Java files here yet, so there is no Spotless or Error Prone setup.
See *No config for a language nobody writes* below.
When the first one is added, the build gets these files.
`settings.gradle.kts` lets Gradle download the JDK that the toolchain names, when the machine does not have it:

```kotlin
plugins {
	id("org.gradle.toolchains.foojay-resolver-convention") version "1.0.0"
}

rootProject.name = "sample"
```

`gradle/libs.versions.toml` holds the versions:

```toml
[versions]
errorprone = "2.50.0"

[libraries]
errorprone-core = { module = "com.google.errorprone:error_prone_core", version.ref = "errorprone" }

[plugins]
spotless = { id = "com.diffplug.spotless", version = "8.10.4" }
errorprone = { id = "net.ltgt.errorprone", version = "5.1.1" }
```

`build.gradle.kts` applies the formatter and the analysis:

```kotlin
import net.ltgt.gradle.errorprone.errorprone

plugins {
	java
	alias(libs.plugins.spotless)
	alias(libs.plugins.errorprone)
}

java {
	toolchain {
		languageVersion = JavaLanguageVersion.of(21)
	}
}

repositories {
	mavenCentral()
}

dependencies {
	errorprone(libs.errorprone.core)
}

tasks.withType<JavaCompile>().configureEach {
	options.compilerArgs.addAll(listOf("-Xlint:all", "-Werror"))
	options.errorprone.error("WildcardImport")
}

spotless {
	java {
		eclipse().configFile("eclipse-formatter.xml")
		importOrder()
		removeUnusedImports()
		trimTrailingWhitespace()
		endWithNewline()
	}
}
```

`eclipse-formatter.xml` sets only the values that are different from the Eclipse defaults:

```xml
<?xml version="1.0" encoding="UTF-8" standalone="no"?>
<profiles version="23">
	<profile kind="CodeFormatterProfile" name="Project" version="23">
		<setting id="org.eclipse.jdt.core.formatter.lineSplit" value="1000"/>
		<setting id="org.eclipse.jdt.core.formatter.comment.line_length" value="1000"/>
		<setting id="org.eclipse.jdt.core.formatter.join_wrapped_lines" value="true"/>
		<setting id="org.eclipse.jdt.core.formatter.tabulation.char" value="tab"/>
		<setting id="org.eclipse.jdt.core.formatter.tabulation.size" value="4"/>
		<setting id="org.eclipse.jdt.core.formatter.indentation.size" value="4"/>
	</profile>
</profiles>
```

- **Built with Gradle, with build scripts in the Kotlin DSL**, which the Kotlin rules below format and lint.
  Versions go in the version catalog, and a custom task is a class in `buildSrc`, not a block in the build script.
- **Java 21 (LTS)**, through the toolchain.
- **Formatted with Spotless and the Eclipse formatter**: `gradle spotlessCheck` checks, and `gradle spotlessApply` fixes.
  The width of the Eclipse formatter can be set, unlike the widths of the usual alternatives.
  It joins a construct into one line when it fits, indents with tabs, removes unused imports and sorts the other imports.
- **Compiled with `-Xlint:all -Werror` and Error Prone**, so that a javac warning or an Error Prone warning makes the build fail.
  javac reports its own warnings first, and the Error Prone findings occur after those are fixed.
- **No wildcard imports**, which Error Prone reports as an error (`WildcardImport`).
- **Explicit types, not `var`.**
  No tool here enforces this rule.

## Kotlin

<!-- DELETE THIS SECTION if the project has no Kotlin. -->

There are no Kotlin files here yet, so there is no ktlint or detekt config either — see *No config for a language nobody writes* below.
When the first one is added, add this to the `.editorconfig` at the root of that project, which ktlint reads:

```ini
[*.{kt,kts}]
indent_style = tab
ktlint_code_style = intellij_idea
max_line_length = 1000
ij_kotlin_allow_trailing_comma = false
ij_kotlin_allow_trailing_comma_on_call_site = false
```

Also create `detekt.yml` next to it, with only the changes to the detekt defaults:

```yaml
complexity:
  active: false
style:
  MaxLineLength:
    maxLineLength: 1000
  ReturnCount:
    active: false
potential-bugs:
  UnsafeCallOnNullableType:
    active: true
comments:
  UndocumentedPublicClass:
    active: true
  UndocumentedPublicFunction:
    active: true
```

- **Built with Gradle, with build scripts in the Kotlin DSL (`.kts`).**
  Dependency versions go in the version catalog `gradle/libs.versions.toml`, not in `buildSrc` objects.
- **Compiler warnings are errors** (`allWarningsAsErrors`), and a library module activates `explicitApi()`, so that each public declaration states its visibility and its type.
- **Shared code goes in `commonMain`.**
  A platform source set holds only the `actual` implementations of `expect` declarations, and the code that only that platform can run.
- **Use the smallest visibility that works**: `private` or `internal`, unless another module needs the declaration.
- **KDoc on every public class and function**, which the two `Undocumented*` rules above enforce.
- **Do not use `!!`.**
  Use `?:`, `requireNotNull` or `checkNotNull`, which say what failed.
  `UnsafeCallOnNullableType` needs type resolution, so only the Gradle task `detektMain` runs it, and the plain `detekt` command does not.
- **Indented with tabs**, as Java.
- **Constants are `UPPER_SNAKE`, and imports are not wildcards**; ktlint enforces both.
- **No trailing commas.**
  ktlint removes them, but it joins only function signatures: a call that is written on many lines stays on many lines.
- **Formatted and linted with `ktlint`, analysed with `detekt`.**
  `ktlint --format` fixes most findings, and `detekt --config detekt.yml --build-upon-default-config` runs the analysis.
  The `complexity` rule set and `ReturnCount` are off for the same reason as the Python complexity limits.
  `MagicNumber` and `ForbiddenComment` stay on, because they enforce "named constants" and "no `TODO` comments".
  <!-- detekt 2.0 runs the ktlint rules itself, through its ktlint wrapper (`dev.detekt:detekt-rules-ktlint-wrapper`).
  Then ktlint is not necessary, by the rule of one tool for each language in *Linters* below.
  detekt 2.0 is only an alpha release, and the stable detekt 1.23.8 wraps an older ktlint release.
  When detekt 2.0 is stable, replace ktlint with the wrapper. -->
- **Change an object with one chain of calls, not with one statement for each change.**
  Use a chain of collection operations (`filter`, `map`, `fold`), `copy()` of a data class, or a scope function (`apply`, `also`, `let`).
  Then the result is one value, and no reader sees the object in a state between two changes.
  No linter enforces this rule, so the reviewer checks it.

```kotlin
// Not this:
val names = mutableListOf<String>()
for (user in users) {
	if (user.active) names.add(user.name)
}
names.sort()
val request = Request()
request.url = url
request.timeout = timeout

// This:
val names = users.filter { it.active }.map { it.name }.sorted()
val request = Request().apply {
	this.url = url
	this.timeout = timeout
}
```

## C# and .NET

<!-- DELETE THIS SECTION if the project has no C#. -->

There are no C# files here yet, so there is no CSharpier or analyzer config either — see *No config for a language nobody writes* below.
When the first one is added, create these files at the root of the solution.
`.config/dotnet-tools.json` pins CSharpier (`dotnet new tool-manifest`, then `dotnet tool install csharpier`), and `.csharpierrc.json` configures it:

```json
{
  "printWidth": 1000,
  "useTabs": true,
  "indentSize": 4,
  "endOfLine": "lf"
}
```

`Directory.Build.props` applies to every project in the solution:

```xml
<Project>
	<PropertyGroup>
		<Nullable>enable</Nullable>
		<ImplicitUsings>enable</ImplicitUsings>
		<AnalysisMode>All</AnalysisMode>
		<EnforceCodeStyleInBuild>true</EnforceCodeStyleInBuild>
		<TreatWarningsAsErrors>true</TreatWarningsAsErrors>
	</PropertyGroup>
</Project>
```

`.editorconfig` sets the analyzer rules and the style rules:

```ini
[*.cs]
dotnet_analyzer_diagnostic.category-Style.severity = warning
dotnet_diagnostic.IDE0055.severity = none
dotnet_diagnostic.IDE0022.severity = none
dotnet_diagnostic.CA1303.severity = none
dotnet_diagnostic.CA1707.severity = none
dotnet_diagnostic.CA1848.severity = none
dotnet_diagnostic.CA1873.severity = none
dotnet_diagnostic.CA2007.severity = none

csharp_style_var_for_built_in_types = false:warning
csharp_style_var_when_type_is_apparent = false:warning
csharp_style_var_elsewhere = false:warning
csharp_style_namespace_declarations = file_scoped:warning
csharp_prefer_braces = true:warning

dotnet_naming_rule.constants_are_upper_snake.symbols = constants
dotnet_naming_rule.constants_are_upper_snake.style = upper_snake
dotnet_naming_rule.constants_are_upper_snake.severity = warning
dotnet_naming_symbols.constants.applicable_kinds = field, local
dotnet_naming_symbols.constants.required_modifiers = const
dotnet_naming_style.upper_snake.capitalization = all_upper
dotnet_naming_style.upper_snake.word_separator = _
```

- **Formatted with CSharpier, pinned in the local tool manifest**: `dotnet tool restore`, then `dotnet csharpier check .`.
  CSharpier 1.x reads `indentSize`, and it ignores `tabSize` and `tabWidth` without a warning.
  It joins a construct that fits on one line and removes its trailing comma, as Biome does.
  It also formats the MSBuild XML files (`.csproj`, `Directory.Build.props`), with the same tabs.
- **The .NET analyzers check the code during the build**, with all rules on, the code style checked in the build, and warnings as errors.
  `IDE0055` (formatting) is off, because CSharpier formats.
  `CA1848` and `CA1873` (logging performance), `CA2007` (`ConfigureAwait`, for libraries) and `CA1303` (localization) are off, because they are for other types of projects.
  `CA1707` is off, because it forbids `UPPER_SNAKE`.
  `IDE0022` is off, so that a method can have a block body or an expression body.
- **Nullable reference types are on.**
- **Constants are `UPPER_SNAKE`**, by the naming rule in `.editorconfig` (`IDE1006`).
- **Explicit types, not `var`** (`IDE0008`).
- **File-scoped namespaces** (`namespace Project;`), and the namespace agrees with the folder (`IDE0130`).
- **Braces on every `if`** (`IDE0011`), as `InsertBraces` does in C and C++.
- **Throw a specific exception type, not `Exception`** (`CA2201`).
- **Native calls use `[LibraryImport]` with `[DefaultDllImportSearchPaths]`** (`CA5392`), so that no DLL loads from an unsafe folder.
- **A project for `net*-windows` builds on Linux with `-p:EnableWindowsTargeting=true`**, for example in CI.

## Go

<!-- DELETE THIS SECTION if the project has no Go. -->

There are no Go files here yet, so there is no `.golangci.yml` either — see *No config for a language nobody writes* below.
When the first one is added, create `.golangci.yml` at the root of the module, with this content:

```yaml
version: "2"
linters:
  enable:
    - godox
    - gosec
    - mnd
  settings:
    godox:
      keywords:
        - TODO
        - FIXME
        - XXX
        - HACK
    gosec:
      includes:
        - G201
        - G202
```

- **Standard idioms, no special style of this project.**
- **Formatted and linted with `golangci-lint`**, which runs many linters in one process, with one config.
  Its default linters include `govet` and `staticcheck`, so `go vet` and `staticcheck` do not run separately.
  `golangci-lint run` lints, `golangci-lint fmt --diff` checks the format, and `golangci-lint fmt` applies it.
  Without a `formatters` section, `golangci-lint fmt` formats as `gofmt` does, and `gofmt` has no width setting, so it keeps long lines as they are.
- **`godox` and `mnd` enforce two rules of *Everywhere***: no `TODO` comments, and named constants.
  `mnd` always permits 0 and 1, and it does not check test files.
- **`gosec` runs only its two rules for SQL built from strings**, for *Code in its own file* above.
  `G202` finds a query built with `+`.
  `G201` finds a query built with `fmt.Sprintf`, but only when a part comes from outside input, for example `os.Args`.
- **CI uses `golangci/golangci-lint-action@v9`**, with the golangci-lint release in `version:`, for example `v2.15`.

## GLSL

<!-- DELETE THIS SECTION if the project has no shaders. -->

- **A shader is in its own file, with its stage as the extension** (`.vert`, `.frag`, `.geom`, `.comp`), as *Code in its own file* above requires.
  `glslangValidator` gets the stage from the extension.
- **The first line is `#version`** (`#version 330 core`, or `#version 300 es` for WebGL 2).
  Without it, the validator uses an old version and rejects modern code.
- **Validated with `glslangValidator <file>`.**
- **Formatted with `clang-format`, with the C and C++ config.**
  `clang-format` reads a shader as C-like code, and its output stays valid GLSL.

## VHDL

<!-- DELETE THIS SECTION if the project has no VHDL. -->

- **VHDL-2008, analysed with GHDL**: `ghdl -a --std=08 <file>`.
  GHDL must analyse a design unit before the units that use it, so a test bench comes after its design.
- **The name of a test bench is `<unit>_test.vhd`.**
- **Do not edit or lint a generated netlist**, as for other generated code.

## Protocol Buffers

<!-- DELETE THIS SECTION if the project has no `.proto` files. -->

There are no `.proto` files here yet, so there is no `buf.yaml` either — see *No config for a language nobody writes* below.
When the first one is added, create `buf.yaml` at the root of the repository, with this content:

```yaml
version: v2
lint:
  use:
    - STANDARD
breaking:
  use:
    - FILE
```

- **Linted with `buf lint` and formatted with `buf format`.**
  `STANDARD` is the rule set that buf recommends: the names, the packages and the layout of the files.
- **`buf breaking` compares each change with the code before it**, and it fails when the change breaks old clients or old generated code.
  `FILE` is the strictest category: it checks the wire format and the generated source code.
- **CI runs the three checks with `bufbuild/buf-action@v1` and `push: false`**, which needs no token for the Buf Schema Registry.
  On a push, the action compares with the commit before it; on a pull request, with the base branch.

## SQL

<!-- DELETE THIS SECTION if the project has no SQL. -->

There are no SQL files here yet, so there is no `.sqlfluff` either — see *No config for a language nobody writes* below.
When the first one is added, create `.sqlfluff` at the root of the repository, with this content:

```ini
[sqlfluff]
dialect = postgres
templater = placeholder
max_line_length = 1000

[sqlfluff:templater:placeholder]
param_style = colon
```

- **Each query is a `.sql` file in the `sql/` directory of the code that runs it**, as *Code in its own file* above requires.
  The values go in as parameters of the driver (`:name`), never as text joined into the query.
- **Linted and formatted with `sqlfluff`**: `sqlfluff lint` checks, and `sqlfluff fix` applies the fixes.
- **`dialect` names the database of the project**, for example `postgres`, `sqlite`, `mysql` or `bigquery`.
  Each dialect has its own parser, and a wrong dialect rejects valid code.
- **`param_style` names the parameter style of the driver**: `colon` for `:name`, `question_mark` for `?`, `dollar` for `$1`.
  The `placeholder` templater replaces the parameters before the parse, so that `sqlfluff` can read the query.
- **A query has one clause on each line, by the default layout rules of `sqlfluff`.**
  That is an exception to "long lines", as *Everywhere* permits where the linter requires it; the width 1000 applies only to the length of a line.

## Shell

<!-- DELETE THIS SECTION if the project has no shell scripts. -->

There are no shell scripts here yet, so there is no `.shellcheckrc` either — see *No config for a language nobody writes* below.
When the first script is added, in [`../.github/scripts/`](../.github/scripts/) or in another place, create `.shellcheckrc` at the root of the repository, with this content:

```text
shell=bash
enable=all
```

- **Linted with `shellcheck`.**
  When a script becomes too complex for `shellcheck`, it must become a Python script — see [`automation-scripts.md`](automation-scripts.md).
- **Formatted with `shfmt`**, with its defaults: an indent of one tab.
  `shfmt -d .` shows the changes, and `shfmt -w .` applies them.

## Makefiles

<!-- DELETE THIS SECTION if the project has no command-line entry points. -->

- **Each project and subproject gives its command-line interface as a `Makefile`**: short names for the commands that people run, not a build system.
  Use it instead of a directory of short shell scripts, and reach the targets of a subproject from the root with `make -C <dir> <target>`.
- **`help` is the default goal**, and it lists each target that a user must call.
- **Recipes are bash**, with `SHELL`, `.SHELLFLAGS`, `.ONESHELL:` and `.DEFAULT_GOAL := help` at the top of the file.
  A reasonably short command line in a recipe is correct.
  Other code belongs in a script that the target calls — see *Code in its own file* above and [`automation-scripts.md`](automation-scripts.md).
- **Constants at the top of the file**, above the first target.
  The constants that a user can override are the arguments: `make bump-version VERSION=1.2.3`.
- **Each target has more than one line, and its first line is `@` and a short comment** that says what the target does.
- **Each target that only gives a command is `.PHONY`**, declared on the line after its recipe.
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
When the first one is added, create `.hadolint.yaml` at the root of the repository, with this content:

```text
ignored:
  - DL3007  # no pin for Docker image tags: these images are for evaluation, not for production
  - DL3008  # no pin for apt-get package versions: these images are for evaluation, not for production
  - DL3013  # no pin for pip package versions: these images are for evaluation
  - DL3018  # no pin for apk package versions: these images are for evaluation
```

- **Linted with `hadolint`**, which also runs `shellcheck` on each `RUN` instruction.
- **A `RUN` instruction holds a reasonably short command line**; longer code is a script that the build copies and runs (`COPY docker/setup.sh /tmp/`, then `RUN sh /tmp/setup.sh`).
  `shellcheck` reads a `RUN` instruction, but no tool reads the code of another language inside it — see *Code in its own file* above.
- **The first Dockerfile comes with a `.dockerignore`**, which has the entries of `.gitignore` and `.git`.
  Docker does not read `.gitignore`, so without it `COPY . .` puts the caches, the virtualenvs and the local settings into the image.
- **Each Compose file is validated with `docker compose config --quiet`**: the schema, the variables and the references between services.
  Validate each combination of files that a command uses, because an override file alone can be incomplete: `docker compose -f compose.base.yml -f compose.test.yml config --quiet`.

## Markdown

- **One sentence per line, and no line wrap at a fixed column.**
- **Linted with `markdownlint`**, configured in [`../.markdownlint-cli2.jsonc`](../.markdownlint-cli2.jsonc).
  Of the style rules, `verify_memory.py` checks only one sentence per line, because markdownlint cannot check it.
  `check_ste.py` checks the STE rule.
  The full set of rules and their reasons are in [`dos-and-donts.md`](dos-and-donts.md).
- **Biome does not format Markdown**, and `biome.jsonc` excludes it.
  The Markdown formatter of Biome pads the table columns and writes `_` for emphasis, against the rules in `.markdownlint-cli2.jsonc`.

## LaTeX

<!-- DELETE THIS SECTION if the project has no LaTeX. -->

A document has this layout:

```text
main.tex           \documentclass, \usepackage{<name>}, and the chapters in order
<name>.sty         the packages and the macros (\ProvidesPackage, \RequirePackage)
chapters/*.tex     one chapter per file, added with \include
figures.tex        the figures and tables, each as a macro that a chapter calls
images/            the raster images, found through \graphicspath
references.bib     the bibliography, for biblatex and biber
```

There is no LaTeX here yet, so there is no `.latexindent.yaml` either — see *No config for a language nobody writes* below.
When the first document is added, create it at the root of that document:

```yaml
defaultIndent: "\t"
noAdditionalIndent:
  document: 0
  item: 1
```

- **Packages and macros go in a `.sty` package**, not in the root file.
- **A figure or a table is a macro in `figures.tex`**, and a chapter places it by its name.
  A drawing is TikZ where possible.
- **The bibliography is a `.bib` file, with biblatex and biber**; `latexmk` runs biber when it is necessary.
- **A label has a type prefix and a kebab-case name**: `chap:introduction`, `sec:method-steps`, `fig:pipeline`, `tab:results`.
- **Each file starts with `% !TeX spellcheck = <language>`**, so that the editor checks each file in its own language.
- **One sentence per line**, as in Markdown.
  No tool enforces this: the sentence mode of `latexindent` splits `А.1` after the dot and changes the output.
- **Indented with tabs by `latexindent`**: `latexindent -k -l -s <file>` checks, and `latexindent -w -l -s -c=<folder> <file>` fixes and puts its backup in `<folder>`.
  It reads `.latexindent.yaml` only from the directory where it runs, so run it from the root of the document.
  The config indents the body of `document`, keeps the lines of an `\item` at the level of the `\item`, and aligns table columns at `&`.
- **Linted with `chktex -q -I0 -n1 -n8 -n24 -n44 <files>`.**
  `-I0` stops it from checking an included file twice.
  Warning 1 (a command that ends with a space) and warning 8 (dash length) read normal text wrongly.
  Warning 24 (a space before `\label`) does no harm after `\section` and `\caption`, and warning 44 asks for the `booktabs` package.
- **Built with `latexmk -pdf main.tex`**, and in CI inside a TeX Live container.
  The PDF is a build artifact, and `.gitignore` excludes it together with the other build files.

## YAML and JSON

YAML and JSON here are configuration: the CI workflows and the linter configs.

- **Formatted and linted with Biome**, configured in [`../biome.jsonc`](../biome.jsonc).
  `npx @biomejs/biome@2.6.8 ci .` checks the syntax, the format and the lint rules, and `npx @biomejs/biome@2.6.8 check --write .` applies the fixes.
  Keep the version in the command, in the lint workflow and in `$schema` the same.
- **Indent with spaces.**
  YAML requires spaces, and the config gives JSON the same style.
- **Comments only in a `.jsonc` file.**
  Biome rejects a comment in a `.json` file, except in the files whose tools accept comments, such as `tsconfig.json`.
- **No duplicate keys.**
  A default rule finds them in JSON, and the config activates `noDuplicateMapKeys` for YAML, because that rule is in the nursery group.
  Biome does not check the YAML 1.1 booleans (`yes`, `no`, `on`, `off`) or octal numbers.
- **`actionlint` checks what a workflow means** — see *GitHub Actions* below; Biome checks only the YAML.

## TOML

TOML here is configuration too: [`scripts/ruff.toml`](scripts/ruff.toml) now, and files such as `Cargo.toml` and `pyproject.toml` in a project.

- **Formatted with `taplo`**, configured in [`../.taplo.toml`](../.taplo.toml): the width 1000, an indent of four spaces, and no alignment of comments.
  A comment has one space before it, so that a new long entry changes one line and not the alignment of a whole block.
  `taplo fmt --check` checks every TOML file, and `taplo fmt` applies the format.

## GitHub Actions

<!-- DELETE THIS SECTION if the project has no CI. -->

The worked example is [`../.github/workflows/lint.yaml`](../.github/workflows/lint.yaml), which lints this knowledge base.

- **Run on every branch.**
  With a branch filter, a workflow stops without a sign for the person who needs it most.
- **Limit the runs with `paths`.**
  A workflow that cannot fail because of a change must not run on that change.
  Include the file of the workflow itself; if not, nobody tests the edits to it.
- **Declare `concurrency` explicitly**, with a key from the workflow and the ref.
  Cancel the replaced runs on side branches.
  Do not cancel runs on the default branch, because a cancelled run there leaves a gap that nobody can interpret.
- **`runs-on: ubuntu-latest`** for each job that does not depend on the platform.
  Use another runner only where the job depends on the platform, and say so in the step name.
  A job that checks that the code is portable runs on a matrix of `ubuntu-latest`, `macos-latest` and `windows-latest`.
- **Declare `permissions`**: start with `contents: read`, and add a scope only when a step needs it.
- **Set up each language and tool that a job uses, with its version, in a step of its own**: for example `actions/setup-python` and `actions/setup-node`.
  The default versions of a runner image change without a sign, and a job that depends on them breaks with a new image.
  Keep the versions in one `env` block of the workflow.
  Install `pipx` with the Python of the job (`python -m pip install pipx`), and run it as `python -m pipx`.
  For a tool that has no setup action, add a step that prints and checks its version.
- **End each step name with a related emoji.**
  The log shows many similar names, and the emoji helps you find the failed one.
- **A `run:` block holds a reasonably short command line, with `shell: bash`.**
  Other code goes in [`../.github/scripts/`](../.github/scripts/) — see *Code in its own file* above.
  Code inside YAML cannot run locally, and it has no tests.
- **Two or three steps that occur together in more than one workflow become a composite action**, written at `.github/actions/<name>/action.yml` and used as `./.github/actions/<name>`.
  Copies become different, and the copy that changes is the copy that nobody looks at.
- **Pin each action to a major tag** (`@v4`), which gets security fixes without a version change.
  Pin an exact version only where a minor release broke this project before, and say which release in a comment.
- **One job for each language**, each with its own `paths` scope.
  Then a change in one language does not wait for a tool set that it cannot affect.
- **Cache all data that runs can use again**: tool sets, dependency trees, build outputs.
  Make the key from a hash of the inputs that decide the content (`hashFiles('**/*.lock')`), so that the cache becomes invalid when it must.
  A fixed key gives an out-of-date cache that nobody sees, and that is worse than no cache.
- **Linted with `actionlint`**, configured in [`../.github/actionlint.yaml`](../.github/actionlint.yaml).
  It also runs `shellcheck` on each `run:` block.
  That is the second reason why a long `run:` block belongs in [`../.github/scripts/`](../.github/scripts/).
  Biome also checks the workflows as YAML files — see *YAML and JSON* above.
- **Audited with `zizmor`**, configured in [`../.github/zizmor.yaml`](../.github/zizmor.yaml): script injection from untrusted input, credentials that stay on disk, and permissions that are too broad.
  By default, zizmor asks for a commit hash in each `uses:`, so the config accepts a major tag, as the pin rule above asks.
  In CI, the `GH_TOKEN` variable activates the audits that read the GitHub API, for example the audit for actions with known vulnerabilities.
- **Check out with `persist-credentials: false`**, unless a later step of the job pushes with git.
  Then the token is not on disk for the other steps of the job.
- **Add a security workflow only when the project needs it**, in its own file, because it does not lint:
  - **gitleaks**, when somebody can commit a secret: it finds keys and tokens in the commits.
    Run the `gitleaks` command, not `gitleaks/gitleaks-action`, which needs a license key for a repository of an organization.
    Check out with `fetch-depth: 0`, so that it reads the full history.
  - **CodeQL**, when the repository is public or has GitHub Code Security.
    It finds security bugs by the data flow from an input to a dangerous call.
    Use the default setup in the code-scanning settings of the repository, which needs no workflow file.
    Use a workflow only to change the queries or the build.

When CI does more than lint (build matrices, release pipelines, scheduled jobs, or anything with secrets), it needs its own `ci.md`.
The criteria are in [`README.md`](README.md).

## Linters

**Use one tool for each language or file format, where one tool can do the work.**
Each tool adds a config, a version to update and a CI step, and two tools on the same files can disagree.
A language has two tools only where no single tool does both jobs, for example `ruff` and `mypy` for Python.
`typos` and `check_ste.py` check the text of every file, not one format, so this rule does not apply to them.

Each language of the project has a row.
A language without a row has no enforcement, so the rules above are only advice for it.

A row is `enforced` only when the config exists *and* CI runs it.
All other rows are `not yet enforced`, and they name the `TODO.md` item that will change that.

| Language | Tool | Config | Command | Status |
| --- | --- | --- | --- | --- |
| All files | `typos` | `_typos.toml`, created with the first false finding | `typos` | enforced (CI) |
| Python | `ruff` (check and format), `mypy --strict` | [`scripts/ruff.toml`](scripts/ruff.toml), or one config shared by all Python projects; `[tool.mypy]` in `pyproject.toml` for the code of the project | `ruff check --config memory/scripts/ruff.toml memory/scripts/`, `ruff format --check --config memory/scripts/ruff.toml memory/scripts/` and `mypy --strict memory/scripts` | enforced (CI) |
| Dart/Flutter | `flutter_lints` or `lints/recommended`, `dart format` | `analysis_options.yaml`, shared from the parent directory | <!-- PLACEHOLDER: `flutter analyze` / `dart analyze` and `dart format --set-exit-if-changed .`, from the directory of each package --> | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| TypeScript/JavaScript | Biome | [`../biome.jsonc`](../biome.jsonc), with the keys for TypeScript added with the first file | `npx @biomejs/biome@2.6.8 ci .` | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| Markdown | `markdownlint`, `verify_memory.py` (one sentence per line), `check_ste.py` | [`../.markdownlint-cli2.jsonc`](../.markdownlint-cli2.jsonc) | `npx markdownlint-cli2 "**/*.md"`, `python memory/scripts/verify_memory.py --strict` and `python memory/scripts/check_ste.py` | enforced (CI); STE findings are warnings |
| Rust | `clippy`, `rustfmt` | `.clippy.toml`, `.rustfmt.toml` | <!-- PLACEHOLDER: the command, with the feature flags --> | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| Kotlin | `ktlint`, `detekt` | `.editorconfig`, `detekt.yml`, created with the first file | `ktlint` and `detekt --config detekt.yml --build-upon-default-config` (or the Gradle task `detektMain`) | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| C# | CSharpier, .NET analyzers | `.csharpierrc.json`, `Directory.Build.props`, `.editorconfig`, created with the first file | `dotnet csharpier check .` and `dotnet build` | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| C/C++ | `clang-format`, `clang-tidy`, `meson format` | `.clang-format`, `.clang-tidy`, `meson.format`, created with the first file | `ninja -C build clang-format-check`, `ninja -C build clang-tidy` and `meson format --check-only --recursive --configuration meson.format` | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| Assembly (NASM) | `nasm -w+all -w-reloc -Werror`, `nasmfmt` | `meson.build` | `nasmfmt -ii 4 -ci 40 $(git ls-files '*.asm')` then `git diff --exit-code` | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| Java | Spotless (Eclipse formatter), Error Prone, `javac -Xlint:all` | `build.gradle.kts`, `eclipse-formatter.xml`, created with the first file | `gradle spotlessCheck` and `gradle compileJava` | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| Go | `golangci-lint` | `.golangci.yml`, created with the first file | `golangci-lint run` and `golangci-lint fmt --diff` | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| GLSL | `glslangValidator`, `clang-format` | `.clang-format`, shared with C/C++ | `glslangValidator <file>` | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| LaTeX | `chktex`, `latexindent` | `.latexindent.yaml`, created with the first document | `chktex -q -I0 -n1 -n8 -n24 -n44 <files>` and `latexindent -k -l -s <files>` | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| VHDL | GHDL | — | `ghdl -a --std=08 <file>` | <!-- PLACEHOLDER: enforced (CI), or not yet enforced with its `TODO.md` item --> |
| Protocol Buffers | `buf lint`, `buf format`, `buf breaking` | `buf.yaml`, created with the first file | `buf lint`, `buf format -d --exit-code` and `buf breaking --against '.git#branch=main'` | not yet enforced — no `.proto` file here yet |
| SQL | `sqlfluff` | `.sqlfluff`, created with the first file | `sqlfluff lint` | not yet enforced — no SQL here yet |
| Shell | `shellcheck`, `shfmt` | `.shellcheckrc`, created with the first script | `shellcheck .github/scripts/*.sh` and `shfmt -d .` | not yet enforced — no scripts here yet |
| Makefile | `checkmake` | `checkmake.ini`, found without a setting | `checkmake Makefile` | not yet enforced — no Makefile here yet |
| Dockerfile | `hadolint` | `.hadolint.yaml`, created with the first file | `hadolint $(git ls-files '*Dockerfile*')` | not yet enforced — no Dockerfile here yet |
| Docker Compose | `docker compose config` | — | `docker compose -f <file> config --quiet`, for each combination of files | not yet enforced — no Compose file here yet |
| YAML and JSON | Biome | [`../biome.jsonc`](../biome.jsonc) | `npx @biomejs/biome@2.6.8 ci .` | enforced (CI) |
| TOML | `taplo` | [`../.taplo.toml`](../.taplo.toml) | `taplo fmt --check` | enforced (CI) |
| GitHub Actions | `actionlint`, `zizmor` | [`../.github/actionlint.yaml`](../.github/actionlint.yaml), [`../.github/zizmor.yaml`](../.github/zizmor.yaml) | `actionlint` and `zizmor .` | enforced (CI) |

<!-- DELETE the rows for the languages that this project does not use.
Also put each remaining command in `commands.md`, because agents look there for commands to run. -->

### Optional linters

The layout does not require these tools, but they help in some projects.
When you adapt the layout, suggest each tool that matches the files or the risks of the project.

| Tool | What it checks | Suggest it when |
| --- | --- | --- |
| `lychee` | The external links in the docs; `verify_memory.py` checks only the internal links | the docs have many external links; run it on a schedule, because a network error makes it fail at random |
| `editorconfig-checker` | Trailing spaces, the final newline and the indent of every file, from `.editorconfig` | the project has file types that no formatter covers |
| `dotenv-linter` | Duplicate keys and wrong quotes in `.env` files | the project commits `.env` templates |
| `xmllint --noout` | That each XML file is well formed | the project has XML files that no build reads |
| gitleaks, CodeQL | Secrets in the commits, and security bugs in the code | see *GitHub Actions* above |

### Where a linter config lives

**A linter config is at the root of the project whose language it lints.**
When several projects use the same language, keep one config for all of them: in their common parent directory, or in one of the projects.
The other projects refer to it, so that a change occurs in one place.

- `ruff`, Biome, `golangci-lint`, `rustfmt`, `clang-format`, `clang-tidy`, `ktlint`, CSharpier, MSBuild (`Directory.Build.props`), `shellcheck` and the Dart analyzer find a config in a parent directory without help.
- `detekt` and `latexindent` do not: give `detekt` its config with `--config`, and run `latexindent` from the directory that holds its config.
- A config in another project needs an explicit reference: `extend = "<path>"` in a `ruff.toml`, `extends` in a `tsconfig.json`, and `include:` in an `analysis_options.yaml`.

### No config for a language nobody writes

**Commit a linter config in the same commit as the first file that it lints, and not before.**

You can write the rules for a language here **before** the language comes, because people read a guideline as advice.
A config and a CI job are enforcement, and enforcement with nothing to enforce has no value.

**The exception is a repository that is older than this layout.**
There, a language existed long before the rule, so it starts with rules and no tools.
Do not add a config only in case it becomes useful.
Mark the language as `not yet enforced` above, and open its `TODO.md` item, as for other conflicts between these rules and the code.

## Enforcement — the worked example

The rules above lint [`scripts/`](scripts/), and this shows that they work on real code, not only in this document.

```bash
ruff check --config memory/scripts/ruff.toml memory/scripts/
ruff format --check --config memory/scripts/ruff.toml memory/scripts/
```

[`scripts/ruff.toml`](scripts/ruff.toml) activates almost all ruff rule groups, and it gives the reason for each rule that it deactivates.
Some of these rules enforce the guidelines above directly.
`magic-value-comparison` (`PLR2004`) is "named constants", `import-outside-top-level` (`PLC0415`) is "imports at the top", and `PTH` is "pathlib, not os.path".
`ANN` is "type hints", `I` is the import order, `FIX` is "no `TODO` comments", and `D` with `DOC` is the docstring convention.
`S602`, `S604`, `S605` and `S608` are "no code in a string" for shell commands and SQL.
`banned-api` (`TID251`) is "no patch in a test".

The same commands run in CI, in [`../.github/workflows/lint.yaml`](../.github/workflows/lint.yaml).
CI runs only what you can run locally; if not, the person who gets a failure cannot reproduce it.

**A new language needs all four parts at the same time.**
The parts are the rules section above, a row in the linter table, the command in [`commands.md`](commands.md), and a job in the lint workflow.
Three parts of four give a rule that nobody runs.
