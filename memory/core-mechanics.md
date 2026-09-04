# Core mechanics — how the central decision is made

*keywords:* <mechanism-name>, <entry-condition>, <exit-condition>, <gate>, source of truth

<!--
  RENAME THIS FILE after the mechanism it describes once the mechanism has a name.
  A named mechanism is easier to reference from a CHANGELOG entry or a TODO item than "core".

  WHY THIS FILE EXISTS:
  `AGENTS.md` says what the project does in five lines; this says how, in enough depth that an agent can predict the system's behavior in a situation the code it is reading does not cover.

  KEEP IT MECHANISM-ONLY.
  History goes in `CHANGELOG.md`, and what was tried and dropped goes in `rejected-ideas.md`.
  Current values live in the Tunables table at the bottom while they fit there, and move to a `parameters.md` of their own when they stop fitting.
  Keep exactly one copy of each value: names in the prose, numbers in one table.
-->

## The core idea

<!--
  PLACEHOLDER: the mechanism in one paragraph, in plain language.
  WHAT: the insight the system is built on — what signal or input it acts on, and why that is expected to carry information.
  WHY: an agent that understands the intent makes better judgment calls in the gaps than one that has only read the implementation.
-->

## Lifecycle

<!--
  PLACEHOLDER: the numbered sequence from trigger to completion.
  WHAT: each step, what it evaluates, and what makes it pass or fail.
  Include the states a unit of work can be in, and what moves it between them.
  WHY: this is the shape agents most often get wrong by reading code.
  The code shows the branches but not which of them are common.
  SAY WHICH PATH IS NORMAL, with its rough share.
  A rare path read as the main one produces confidently wrong analysis.
-->

## Data flow

<!--
  PLACEHOLDER: what moves between components at runtime.
  WHAT: the producers, the transport (queue, socket, function call, file), the consumers, and the cadence.
  WHY: it locates where to look when something is stale or missing, which is usually the first question in an incident.
-->

## The gate

<!--
  PLACEHOLDER: the condition that decides whether the system acts at all.
  WHAT: the exact rule, including its edge semantics.
  State whether matching is exact or permissive, and what "not configured" means — silently permitted, or silently blocked.
  WHY: semantics like these are invisible in the code and produce a system that appears broken rather than misconfigured.
  DELETE THIS SECTION if the system always acts.
-->

## Termination and exit order

<!--
  PLACEHOLDER: the ways a unit of work ends, IN PRIORITY ORDER, and which wins when two fire at once.
  WHY: priority between concurrent exits is almost never written down, and almost always assumed differently by the next person.
-->

## Source of truth

<!--
  PLACEHOLDER: the file that IS the configuration, versus the files that merely look authoritative.
  WHAT: name the one file that decides behavior, state exactly how it is matched or applied, and say what ABSENCE from it means.
  Then name the near-miss files it is routinely confused with, and what those actually control.
  ALWAYS ANSWER: "if X is missing from this file, is that meaningful, or just unset?"
  Silent-default versus meaningful-absence is the trap, and an agent reading a snapshot instead of the source of truth will report confidently wrong state.
  DELETE THIS SECTION if the project has exactly one config file with obvious semantics.
-->

## Components

<!--
  PLACEHOLDER: the modules that carry the system's actual behavior.
  WHAT: one bullet per component — its file, what it does, and the non-obvious constraint that will otherwise be rediscovered painfully.
  A required setting and the failure it prevents, a size or shape invariant, an output location, a superseded predecessor that should be deleted.
  WHY: this records facts that are true but invisible in the code.
  RULE: only write a bullet when it carries a constraint or a gotcha.
  A bullet that restates the filename is noise.
-->

## Tunables

<!--
  PLACEHOLDER: the knobs this mechanism reads.
  WHY THE "READ IN" COLUMN: a value with no named reader cannot be checked against the code, so nobody trusts the table, so nobody updates it.
  It is the column that keeps the rest honest.
  MARK EXPLICITLY which knobs are safety controls rather than quality controls, because those must not be tuned by optimizing whatever metric leads the reports.
  MARK DEAD KNOBS as dead rather than deleting them, or they get rediscovered and "fixed" back into use.
  WHEN THIS TABLE OUTGROWS THE FILE, move it to a `parameters.md` of its own.
-->

| Tunable | Value | Read in | What it does |
| --- | --- | --- | --- |
| <!-- name --> | <!-- value --> | <!-- file:symbol --> | <!-- effect --> |
