# <project-name>

<!--
  PLACEHOLDER: the name of the repository, as the level-1 heading above.
  Then a definition in one sentence, then one paragraph with the main facts.
  WHAT: what this project IS (the noun), for whom, and on what.
  WHY: most readers read only the first paragraph to its end.
  A person who does not know the domain must understand it, so do not use terms that the file defines later.
  SHAPE: sentence 1 is the noun — "A <thing> that <does> for <whom>".
  Paragraph 2 is the pipeline in short: what goes in, what changes it, and what comes out.
-->

## How it works, in one paragraph

<!--
  PLACEHOLDER: the core mechanism, in one paragraph.
  WHAT: the actual decision loop or transformation loop: what starts it, what it calculates, what it does with the result, and what stops it.
  WHY: this paragraph is the most important one.
  A person who reads only this paragraph must be able to predict approximately what the system does in a given situation.
  RULE: if you need a second paragraph, put the extra text in `memory/core-mechanics.md`.
  Keep this paragraph correct and short.
-->

## Where things stand

<!--
  PLACEHOLDER: the real, current numbers of the project.
  WHAT: the main measurements, with their sample sizes, their uncertainty, and the difference between the optimistic measurement and the pessimistic one.
  Name the largest cost or the main limit.
  WHY: start with the WEAKER number.
  If a README makes its own numbers look better than they are, every later reader, human or agent, quotes the high number.
  When this section shows the uncertainty and the known difference, readers can trust the rest of the knowledge base.
  SHAPE: a short bullet list.
  Each bullet is one measurement, its context, and what it proves and does not prove.
  When `memory/` contains the limits of the numbers, end this section with a one-line pointer to them.
  Then nobody quotes a number without its limits.
  DELETE THIS SECTION if the project has no numerical success criterion, but first think about whether that is a gap.
-->

## Setup

<!--
  PLACEHOLDER: the exact commands that prepare a new clone so that it can run.
  WHAT: the installation of the tools and the dependencies, and the preparation of the config and the secrets.
  WHY: people type these commands often and forget them often.
  Include the variants for each operating system that this project uses, because a wrong activation path costs a minute each time.
  MUST INCLUDE how to supply the secrets: copy a committed `*.example.*` template to an ignored real file.
  Also include each shell command that is not obvious.
-->

```bash
<setup-commands>
```

## Useful commands

<!--
  PLACEHOLDER: the few commands that cover most of the real work here.
  WHAT: one line for each command, with a comment at the end that says what it produces.
  Put them in the order of the pipeline, and put the test command last.
  WHY: this is the short list for a person who is new to the project.
  The full reference, with the flags and the problems, is `memory/commands.md`.
  Keep this list short, and let that file be complete.
-->

```bash
<commands>
```

## Documentation

- [`AGENTS.md`](AGENTS.md) — orientation, repository layout, and the work rules
- [`memory/`](memory/README.md) — the knowledge base: how things work now, the house rules, the problems of the environment, and what was tried and rejected
- [`CHANGELOG.md`](CHANGELOG.md) — what changed, when, and the evidence
- [`TODO.md`](TODO.md) — the open work

## Deployment

<!--
  PLACEHOLDER: how this project gets to production, in three lines or fewer.
  WHAT: the mechanism (container, service manager, CI, by hand), where the units are, and the one command that deploys.
  WHY: deployment details become out of date faster than other details.
  Keep only the entry point here, and put the procedure in a `memory/deployment.md`.
  DELETE THIS SECTION if nothing is deployed.
-->
