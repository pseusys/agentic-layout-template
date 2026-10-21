# Commands

*keywords:* commands, invocation, flags, entrypoint, rebuild, test command

Every routine invocation, with the flags actually used.
[`../README.md`](../README.md) carries the short list for humans; this is the full reference agents copy from.

<!--
  WHY THIS FILE EXISTS:
  agents copy commands verbatim, so a flag that is wrong here is wrong in every future session.
  It lives in `memory/` rather than in `AGENTS.md` because it is depth, and because it changes on a different schedule than the orientation around it.
  RULES:
    - Group in pipeline order, not alphabetically.
      Someone looking for a command usually knows which stage they are in.
    - Every command must run as written, from the repository root.
      Test them; a command reference nobody has run is a list of guesses.
    - One trailing comment per line saying what it PRODUCES, not what it is called.
    - Include the environment prelude as the first block, because everything else assumes it.
-->

## Prelude

<!--
  PLACEHOLDER: the activation and environment loading that every other command assumes.
  WHY IT GOES FIRST: every failure here happens on the first command and looks like a broken pipeline rather than a broken shell.
-->

```bash
<environment-setup>
```

## \<Pipeline stage\>

<!--
  PLACEHOLDER: one section per stage, in execution order.
  Name the sections after the stage, so the table of contents reads as the pipeline.
-->

```bash
<command>   # what it produces
```

## Checks

<!--
  PLACEHOLDER: the cheap check and the full one, in that order.
  MUST INCLUDE the cheapest correctness check that runs in seconds — a parse, a typecheck, a lint — because the point of it is that it is cheap enough to run every time.
  Say explicitly whether the test suite runs in CI or only by hand.
-->

```bash
<cheap-check>                          # runs in seconds, run it after every edit
<full-test-suite>                      # run before committing
python memory/scripts/verify_memory.py # docs: links, indexes, markdown rules
```

## Linting

<!--
  PLACEHOLDER: one line per language the project uses, matching the linter table in `coding-guidelines.md`.
  Adding a language means adding it in both places; a linter that is configured but never invoked enforces nothing.
-->

```bash
ruff check --config memory/scripts/ruff.toml memory/scripts/            # the automation scripts here
ruff format --check --config memory/scripts/ruff.toml memory/scripts/   # their formatting; drop --check to apply it
actionlint                                                              # workflows, plus shellcheck on run: blocks
yamllint --strict .                                                     # every YAML file: syntax and layout
npx @prantlf/jsonlint@16                                                # every JSON file: syntax, comments, duplicate keys
npx markdownlint-cli2 "**/*.md"                                         # markdown, if Node is available
<project-linters>                                                       # one line per language in use
```

## Commands whose output is easy to misread

<!--
  PLACEHOLDER: the ones that need a warning, not just a listing.
  WHAT: the command, then one line on the specific misreading it invites.
  WHY: a command that reports something plausible and wrong costs more than a command that fails.
  DELETE THIS SECTION if no command here has that property, but look first — most projects have one.
-->

## Platform notes

<!--
  PLACEHOLDER: prefixes and escapes that are not obvious and are needed every time on this platform.
  Keep the traps themselves in `gotchas.md`; keep only the working incantation here.
-->
