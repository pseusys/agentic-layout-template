# Keyword index — what to read, and when

*keywords:* keyword index, routing, triggers, when to read, what to read

A lookup from **the words that show up in a request** to **the documents that answer them**.

<!--
  WHY THIS FILE EXISTS:
  the rest of the layout is careful about writing things down and silent about reading them back.
  An agent that reads nothing repeats a solved problem; an agent that reads everything burns its context before it starts.
  This file is the middle: a cheap scan at the top of a task that turns a request into a short reading list.

  HOW IT DIFFERS FROM `README.md`:
  the index in `README.md` is keyed by what a file CONTAINS, for someone browsing.
  This is keyed by what a USER SAYS, for an agent that has just been handed a task and does not yet know what it will need.
  The same file appears in both, described differently, and that duplication is the point.

  MAINTENANCE — this is the rule that keeps it alive:
  every commit that adds, renames or deletes a `memory/` document updates this table in the same commit.
  A stale trigger is worse than a missing one, because it sends an agent to a file that no longer answers the question.
-->

## How to use it

Scan the request for any trigger below, then read what it points to.
Match generously: triggers are stems and near-synonyms, not exact strings.
If two rows match, read both; if none do, read nothing extra and proceed.

## How to add a row

<!--
  RULES FOR GOOD TRIGGERS — these are what make the table get used instead of skipped:
    - Write the words a USER would say, not the words the file uses about itself.
      Someone asks to "make it faster", not to "consult the performance log".
    - Include the failure phrasing, not just the feature name.
      "it hangs", "wrong number", "can't import" are how problems actually arrive.
    - Include the synonyms you personally would not have chosen.
      The trigger has to fire for the phrasing you did not anticipate.
    - Three to six triggers per document.
      One is too narrow to fire; a dozen fires on everything and the table stops meaning anything.
    - Every document in `memory/` appears in at least one row, or it will never be read.
-->

| Trigger words | Read |
| --- | --- |
| new idea, proposal, why don't we, have we tried, suggestion, improvement | [`rejected-ideas.md`](rejected-ideas.md) |
| encoding, unicode, path, shell, venv, import error, works on my machine, crash on startup | [`gotchas.md`](gotchas.md) |
| how do I run, command, invocation, flags, rebuild, entrypoint, script to run | [`commands.md`](commands.md) |
| how does it work, why does it do that, the logic, the flow, config semantics, source of truth | [`core-mechanics.md`](core-mechanics.md) |
| workflow, commit, refactor, is this ok to change, review, evidence | [`dos-and-donts.md`](dos-and-donts.md) |
| wording, writing style, STE, simplified english, plain language, commit message, comment text | [`dos-and-donts.md`](dos-and-donts.md) |
| style, lint, formatting, formatter, type hints, docstring, imports, naming, line length, ruff, clippy, flutter_lints, prettier, c, c++, meson, clang-format, clang-tidy, java, spotless, kotlin, detekt, c#, csharpier, notebook, glsl, shader, vhdl, gofmt, nasm, assembly, latex, yamllint, jsonlint, yaml, json, makefile | [`coding-guidelines.md`](coding-guidelines.md) |
| again, every time, repetitive, by hand, automate, script this | [`automation-scripts.md`](automation-scripts.md) |
| ci, workflow, github actions, pipeline, build failed, red build | [`coding-guidelines.md`](coding-guidelines.md) |
| when did this change, who changed, regression, it used to, history | [`../CHANGELOG.md`](../CHANGELOG.md) and [`changelog-archive/`](changelog-archive/) |
| what's next, roadmap, open work, what's left, backlog | [`../TODO.md`](../TODO.md) |

<!--
  PLACEHOLDER: one row per document this project grows.
  Examples of the SHAPE, for documents that do not exist yet and may never:
    | schema, column, units, one row is, migration, split, partition | `data-model.md` |
    | what is X set to, threshold, tunable, env var, is that the live value | `parameters.md` |
    | is that number real, accuracy, benchmark, how good is it, can we trust | `interpreting-evaluation.md` |
    | deploy, release, rollback, production, it works locally but | `deployment.md` |
    | rate limit, 429, the API returns, provider, their docs say | `external-apis.md` |
-->
