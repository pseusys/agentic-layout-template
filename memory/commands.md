# Commands

*keywords:* commands, invocation, flags, entrypoint, rebuild, test command

This file holds each routine command, with the flags that people use.
[`../README.md`](../README.md) has the short list for people; this file is the full reference that agents copy from.

<!--
  WHY THIS FILE EXISTS:
  agents copy commands exactly, so a wrong flag here is wrong in every later session.
  It is in `memory/` and not in `AGENTS.md`, because it is a detail, and because it changes at a different time than the orientation.
  RULES:
    - Sort the commands in the order of the pipeline, not in the order of the alphabet.
      A person who looks for a command usually knows the stage.
    - Each command must run as written, from the root of the repository.
      Test them: a command reference that nobody ran is a list of guesses.
    - Write one comment at the end of each line that says what the command PRODUCES, not what its name is.
    - Put the environment prelude in the first block, because all other commands need it.
-->

## Prelude

<!--
  PLACEHOLDER: the activation and the environment setup that all other commands need.
  WHY IT GOES FIRST: each failure here occurs at the first command, and it looks like a broken pipeline, not like a broken shell.
-->

```bash
<environment-setup>
```

## \<Pipeline stage\>

<!--
  PLACEHOLDER: one section for each stage, in the order in which the stages run.
  Give each section the name of its stage, so that the table of contents reads as the pipeline.
-->

```bash
<command>   # what it produces
```

## Checks

<!--
  PLACEHOLDER: the fast check and the full check, in this order.
  MUST INCLUDE the fastest correctness check that runs in seconds: a parse, a type check or a lint.
  It is fast enough to run each time.
  Say clearly if the test suite runs in CI or only by hand.
-->

```bash
<cheap-check>                          # runs in seconds; run it after each edit
<full-test-suite>                      # run it before you commit
python memory/scripts/verify_memory.py # docs: links, indexes, one sentence per line
```

## Lint

<!--
  PLACEHOLDER: one line for each language of the project, in agreement with the linter table in `coding-guidelines.md`.
  A new language needs an entry in both places: a linter that is configured but that nobody runs enforces nothing.
-->

```bash
ruff check --config memory/scripts/ruff.toml memory/scripts/            # the automation scripts here
ruff format --check --config memory/scripts/ruff.toml memory/scripts/   # their format; remove --check to apply it
pipx run mypy --strict memory/scripts                                   # the types of the automation scripts
pipx run pytest memory/scripts                                          # the tests of the automation scripts
actionlint                                                              # workflows, and shellcheck on run: blocks
pipx run zizmor .                                                       # security of the workflows
pipx run typos                                                          # spelling in every file
pipx run taplo fmt --check                                              # every TOML file: format; remove --check to apply it
npx @biomejs/biome@2.6.8 ci .                                           # every JSON and YAML file: syntax, format, duplicate keys; "check --write" fixes
npx markdownlint-cli2 "**/*.md"                                         # every Markdown file: all style rules except one sentence per line
python memory/scripts/check_ste.py                                      # STE: long sentences, contractions, replaced words, phrasal verbs
<project-linters>                                                       # one line for each language in use
git status --short                                                      # after all checks: empty, or a tool made a file that .gitignore does not list
```

## Commands whose output is easy to misread

<!--
  PLACEHOLDER: the commands that need a warning, not only a place in a list.
  WHAT: the command, then one line about the specific wrong reading that it causes.
  WHY: a command that reports something wrong that looks correct costs more than a command that fails.
  DELETE THIS SECTION if no command here has this property, but look first, because most projects have one.
-->

## Platform notes

<!--
  PLACEHOLDER: the prefixes and escapes that are not obvious and that this platform needs each time.
  Keep the problems themselves in `gotchas.md`, and keep only the command that works here.
-->
