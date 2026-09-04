# <project-name>

<!--
  PLACEHOLDER: the repository's name, as the level-1 heading above.
  Then a one-sentence definition, then one paragraph of substance.
  WHAT: what this project IS (the noun), for whom, and on what.
  WHY: the first paragraph is the only part most readers finish.
  It must be understandable to someone who has never seen the domain, without jargon that is defined later in the file.
  SHAPE: sentence 1 is the noun — "A <thing> that <does> for <whom>".
  Paragraph 2 is the pipeline in one breath: what goes in, what transformation happens, what comes out.
-->

## How it works, in one paragraph

<!--
  PLACEHOLDER: the core mechanism, compressed to a single paragraph.
  WHAT: the actual decision or transformation loop — what triggers it, what it computes, what it does with the result, and what ends it.
  WHY: this paragraph is the load-bearing one.
  Anyone who reads only this should be able to predict roughly what the system does in a given situation.
  RULE: if you need a second paragraph, the extra material belongs in `memory/core-mechanics.md`.
  Keep this one honest and short.
-->

## Where things stand

<!--
  PLACEHOLDER: the project's real, current numbers.
  WHAT: the headline measurements, with their sample sizes, their uncertainty, and the gap between the optimistic measurement and the pessimistic one.
  State the dominant cost or limiting factor explicitly.
  WHY: lead with the WEAKER figure.
  A README that oversells its own metrics trains every future reader, human or agent, to quote the inflated number.
  Publishing the uncertainty and the known gap here is what makes the rest of the knowledge base credible.
  SHAPE: a short bullet list, each bullet one measurement plus its context plus what it does and does not prove.
  Once the caveats are written down in `memory/`, end this section with a one-line pointer to them, so no number is quoted without them.
  DELETE THIS SECTION if the project has no quantitative success criterion, but consider first whether that is a gap rather than a property.
-->

## Setup

<!--
  PLACEHOLDER: the exact commands that take a fresh clone to a runnable state.
  WHAT: toolchain install, dependency install, config and secrets bootstrap.
  WHY: these are the commands typed most often and misremembered most often.
  Include the OS-specific variants actually used here, because a wrong activation path costs a real minute every time.
  MUST INCLUDE how secrets are supplied — a committed `*.example.*` template copied to an ignored real file — and any non-obvious shell incantation.
-->

```bash
<setup-commands>
```

## Useful commands

<!--
  PLACEHOLDER: the handful of commands that cover most real work here.
  WHAT: one line per command, with a trailing comment saying what it produces.
  Group them in pipeline order, then the test invocation last.
  WHY: this is the short list for a human arriving cold.
  The full reference, including the flags and the traps, is `memory/commands.md` — keep this one short, and let that one be complete.
-->

```bash
<commands>
```

## Documentation

- [`AGENTS.md`](AGENTS.md) — orientation, repo layout, and the working rules
- [`memory/`](memory/README.md) — the knowledge base: how things work now, the house rules, the environment traps, and what was tried and rejected
- [`CHANGELOG.md`](CHANGELOG.md) — what changed, when, and the evidence
- [`TODO.md`](TODO.md) — what's open

## Deployment

<!--
  PLACEHOLDER: how this reaches production, in three lines or fewer.
  WHAT: the mechanism (container, service manager, CI, manual), where the units live, and the one command that deploys.
  WHY: deployment detail rots fastest.
  Keep only the entrypoint here, and put the procedure in a `memory/deployment.md`.
  DELETE THIS SECTION if nothing is deployed.
-->
