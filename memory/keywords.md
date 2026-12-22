# Keyword index — what to read, and when

*keywords:* keyword index, routing, triggers, when to read, what to read

This file connects **the words that occur in a request** to **the documents that answer them**.

<!--
  WHY THIS FILE EXISTS:
  the rest of the layout tells you carefully how to write facts down, but it says nothing about how to read them back.
  An agent that reads nothing solves a solved problem again; an agent that reads everything fills its context before it starts.
  This file is the middle way: a fast scan at the start of a task, which changes a request into a short reading list.

  HOW IT IS DIFFERENT FROM `README.md`:
  the index in `README.md` is sorted by what a file CONTAINS, for a person who looks around.
  This file is sorted by what a USER SAYS, for an agent with a new task that does not know yet what it needs.
  The same file is in both indexes with different descriptions, and that is intentional.

  MAINTENANCE — this rule keeps the file useful:
  each commit that adds, renames or deletes a `memory/` document also updates this table.
  An out-of-date trigger is worse than a missing one, because it sends an agent to a file that does not answer the question any more.
-->

## How to use it

Look for the triggers below in the request, then read the documents that they name.
Accept similar words: a trigger is a word stem or a near synonym, not an exact text.
If two rows match, read both; if no row matches, read nothing more and continue.

## How to add a row

<!--
  RULES FOR GOOD TRIGGERS — these rules make agents use the table and not skip it:
    - Write the words that a USER would say, not the words that the file uses about itself.
      Somebody asks to "make it faster", not to "consult the performance log".
    - Include the words of a failure, not only the name of the feature.
      In reality, problems come as "it hangs", "wrong number" or "can't import".
    - Include the synonyms that you would not choose yourself.
      The trigger must also match the words that you did not expect.
    - Three to six triggers for each document.
      One trigger is too narrow to match; twelve triggers match everything, and the table stops to have a meaning.
    - Each document in `memory/` is in at least one row; if not, nobody will read it.
-->

| Trigger words | Read |
| --- | --- |
| new idea, proposal, why don't we, have we tried, suggestion, improvement, try again, reconsider a rejection | [`rejected-ideas.md`](rejected-ideas.md) |
| encoding, unicode, path, shell, venv, import error, works on my machine, crash on startup | [`gotchas.md`](gotchas.md) |
| how do I run, command, invocation, flags, rebuild, entrypoint, script to run | [`commands.md`](commands.md) |
| how does it work, why does it do that, the logic, the flow, config semantics, source of truth | [`core-mechanics.md`](core-mechanics.md) |
| workflow, commit, refactor, is this ok to change, review, evidence, search and replace in all files | [`dos-and-donts.md`](dos-and-donts.md) |
| test, mock, patch, monkeypatch, flaky test, random seed, regression test, the test passes but | [`coding-guidelines.md`](coding-guidelines.md), *Tests*, and [`dos-and-donts.md`](dos-and-donts.md), *Evidence* |
| UnicodeEncodeError, cp1252, ascii, console output, print, help text | [`coding-guidelines.md`](coding-guidelines.md) |
| cross-platform, portable, port to, linux, macos, windows, arm64, browser, terminal, device, only works on | [`coding-guidelines.md`](coding-guidelines.md), *Platforms* |
| privacy, personal, private, quote the user, user name, home directory, my machine | [`dos-and-donts.md`](dos-and-donts.md), *Documentation* |
| wording, writing style, STE, simplified english, plain language, commit message, comment text, check_ste | [`dos-and-donts.md`](dos-and-donts.md) |
| style, lint, formatting, formatter, type hints, docstring, imports, naming, line length, code in a string, inline sql, embed, sql, sqlfluff, ruff, clippy, flutter_lints, biome, c, c++, meson, clang-format, clang-tidy, java, spotless, kotlin, detekt, c#, csharpier, notebook, glsl, shader, vhdl, gofmt, golangci-lint, nasm, assembly, latex, yaml, json, makefile, typos, spelling, mypy, type check, toml, taplo, shfmt, protobuf, buf, docker compose | [`coding-guidelines.md`](coding-guidelines.md) |
| again, every time, repetitive, by hand, automate, script this | [`automation-scripts.md`](automation-scripts.md) |
| long job, long run, checkpoint, resume, crash, hang, interrupted, restart, training run, smoke run, queue, log stuck at 0% | [`coding-guidelines.md`](coding-guidelines.md) |
| launch, background job, is it still running, it stopped, session ended, machine busy, out of memory | [`dos-and-donts.md`](dos-and-donts.md), *Work with the user* |
| gitignore, dockerignore, untracked, cache, venv, lock file, new file appeared, compare results, reproduce a number, changed a default, settings of a checkpoint | [`dos-and-donts.md`](dos-and-donts.md) |
| write a proposal, change of direction, draft, temp doc, work in progress, not settled | [`dos-and-donts.md`](dos-and-donts.md), the temp-doc rule |
| project stops, close the project, shut down, new doc, which file to create | [`README.md`](README.md), the growth table |
| ci, workflow, github actions, pipeline, build failed, red build, runner image, setup-python, pipx, zizmor, secrets, gitleaks, codeql | [`coding-guidelines.md`](coding-guidelines.md) |
| when did this change, who changed, regression, it used to, history | [`../CHANGELOG.md`](../CHANGELOG.md) and [`changelog-archive/`](changelog-archive/) |
| what's next, roadmap, open work, what's left, backlog | [`../TODO.md`](../TODO.md) |

<!--
  PLACEHOLDER: one row for each document that this project adds.
  Examples of the SHAPE, for documents that do not exist yet and possibly never will:
    | schema, column, units, one row is, migration, split, partition | `data-model.md` |
    | what is X set to, threshold, tunable, env var, is that the live value | `parameters.md` |
    | is that number real, accuracy, benchmark, how good is it, can we trust | `interpreting-evaluation.md` |
    | deploy, release, rollback, production, it works locally but | `deployment.md` |
    | rate limit, 429, the API returns, provider, their docs say | `external-apis.md` |
-->
