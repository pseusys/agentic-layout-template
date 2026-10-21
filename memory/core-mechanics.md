# Core mechanics — how the central decision is made

*keywords:* <mechanism-name>, <entry-condition>, <exit-condition>, <gate>, source of truth

<!--
  RENAME THIS FILE after the mechanism that it describes, when the mechanism has a name.
  A CHANGELOG entry or a TODO item can refer to a named mechanism more easily than to "core".

  WHY THIS FILE EXISTS:
  `AGENTS.md` says what the project does in five lines.
  This file says how it does it.
  It gives enough detail for an agent to predict the behavior of the system in a situation that the code does not show.

  KEEP ONLY THE MECHANISM HERE.
  The history goes in `CHANGELOG.md`, and what was tried and stopped goes in `rejected-ideas.md`.
  The current values go in the Settings table at the bottom while they fit there.
  When they do not fit any more, move them to a separate `parameters.md`.
  Keep exactly one copy of each value: the names in the prose, and the numbers in one table.
-->

## The core idea

<!--
  PLACEHOLDER: the mechanism in one paragraph, in simple words.
  WHAT: the idea that the system uses: which signal or input it acts on, and why that input is expected to carry information.
  WHY: an agent that understands the intent makes better decisions in the gaps than an agent that only read the implementation.
-->

## Lifecycle

<!--
  PLACEHOLDER: the numbered sequence from the trigger to the end.
  WHAT: each step, what it checks, and what makes it pass or fail.
  Include the states that a unit of work can have, and what moves it from one state to another.
  WHY: agents that read only the code often understand this sequence wrongly.
  The code shows the branches, but not which branches occur often.
  SAY WHICH PATH IS NORMAL, with its approximate share.
  If an agent reads a rare path as the main path, it gives a wrong analysis with confidence.
-->

## Data flow

<!--
  PLACEHOLDER: what moves between the components at run time.
  WHAT: the producers, the transport (queue, socket, function call, file), the consumers, and how often data moves.
  WHY: it shows where to look when data is out of date or missing, and that is usually the first question in an incident.
-->

## The gate

<!--
  PLACEHOLDER: the condition that decides if the system acts at all.
  WHAT: the exact rule, with its behavior at the limits.
  Say if the match is exact or permissive, and what "not configured" means: permitted without a message, or blocked without a message.
  WHY: the code does not show this behavior, and it makes a system look broken when it only has a wrong config.
  DELETE THIS SECTION if the system always acts.
-->

## Termination and exit order

<!--
  PLACEHOLDER: the ways in which a unit of work ends, IN THE ORDER OF PRIORITY.
  Also say which one wins when two occur at the same time.
  WHY: nobody writes down the priority between exits that occur at the same time, and the next person almost always assumes a different priority.
-->

## Source of truth

<!--
  PLACEHOLDER: the file that IS the configuration, and the files that only look like the configuration.
  WHAT: name the one file that decides the behavior, and say exactly how the system matches or applies it.
  Also say what it means when an item is NOT in it.
  Then name the similar files that people often confuse with it, and what those files control in reality.
  ALWAYS ANSWER: "if X is not in this file, does that have a meaning, or is X only not set?"
  The trap is the difference between a default without a message and a missing item with a meaning.
  An agent that reads a copy, and not this file, reports a wrong state with confidence.
  DELETE THIS SECTION if the project has exactly one config file, and its meaning is obvious.
-->

## Components

<!--
  PLACEHOLDER: the modules that contain the actual behavior of the system.
  WHAT: one bullet for each component: its file, what it does, and the limit that is not obvious.
  Without the bullet, somebody must find that limit again, with difficulty.
  For example: a necessary setting and the failure that it prevents, or a fixed size or shape.
  Other examples are a location of output, and an old version that somebody must delete.
  WHY: this records facts that are true, but that the code does not show.
  RULE: write a bullet only when it gives a limit or a trap.
  A bullet that only repeats the file name is noise.
-->

## Settings

<!--
  PLACEHOLDER: the settings that this mechanism reads.
  WHY THE "READ IN" COLUMN: nobody can compare a value without a named reader with the code.
  Then nobody trusts the table, and nobody updates it.
  This column keeps the other columns correct.
  MARK CLEARLY which settings control safety and which settings control quality.
  Nobody must tune a safety setting to improve the main metric of the reports.
  MARK A SETTING THAT NOTHING READS as dead, and do not delete it; if not, somebody finds it again and "repairs" it back into use.
  WHEN THIS TABLE IS TOO LARGE FOR THE FILE, move it to a separate `parameters.md`.
-->

| Setting | Value | Read in | What it does |
| --- | --- | --- | --- |
| <!-- name --> | <!-- value --> | <!-- file:symbol --> | <!-- effect --> |
