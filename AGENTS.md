# AGENTS.md — orientation for AI coding assistants

Read this first, then follow a pointer.
Depth lives in [`memory/`](memory/README.md), not here — this file is the map.

## Before you start

Reading everything every session is as wrong as reading nothing.
Read what this task makes relevant, before acting rather than after:

- **Scan the request against [`memory/keywords.md`](memory/keywords.md)** and open what it routes you to.
- **Before proposing an idea**, grep [`memory/rejected-ideas.md`](memory/rejected-ideas.md).
  One grep is cheaper than one investigation.
- **Before debugging anything environment-shaped** — encoding, paths, shell, a library that will not import — read [`memory/gotchas.md`](memory/gotchas.md).
- **Before running a command you are inventing**, check [`memory/commands.md`](memory/commands.md) for the one that exists.
- **Before calling a change done**, re-read the evidence rules in [`memory/dos-and-donts.md`](memory/dos-and-donts.md).

## Development routine

Every feature goes through these steps, in order.
Skipping one is a decision to be stated out loud, not a default.

<!--
  If the agent tooling used on this project already supplies an equivalent
  workflow -- a skill set or plugin with its own brainstorm/plan/execute/finish
  steps -- point at it here instead of restating the steps below: name it and
  how it is invoked, then delete steps 1-9.
  Keeping one routine in one place is the point; a routine described twice is
  a routine that drifts the moment one copy is updated and the other is not.
-->

1. **Plan.**
   Do not invent an answer to a question that would change the design; put the question in the plan instead.
2. **Present the plan and wait** for the user to confirm.
   A plan that was never shown is a plan nobody agreed to.
3. **Write the tests first**, so they fail before anything is implemented.
   A test written afterwards tests the implementation, not the requirement.
4. **Implement**, following [`memory/coding-guidelines.md`](memory/coding-guidelines.md).
5. **Work out what the change invalidated**: builds, generated artifacts, trained models, caches, downstream components, and which tests cover the blast radius.
   Write the list down before running anything, to notice what you would otherwise skip.
6. **Re-run the cheap half of that list now, queue the expensive half.**
   Anything long, costly or irreversible becomes a `TODO.md` item with What / How / Why, in the tier matching when it can happen.
7. **Run the tests.**
8. **Run the linters** for every language the change touched — see the linter table in [`memory/coding-guidelines.md`](memory/coding-guidelines.md).
9. **Report**, in the shape below, naming: the feature, the tests added and whether they pass, which invalidated steps were re-run and what they returned, which were deferred and where, and what changed in `TODO.md`.

Documentation is updated in the same step as the change, not after step 9.

## What this is

<!--
  PLACEHOLDER: what the project is, as a numbered pipeline.
  WHAT: 3-5 numbered steps, each one stage of the system, in execution order.
  Then the environment facts an agent needs before it runs anything: storage/persistence layer, the working directory, the runtime and how to activate it, where secrets live and how to load them.
  WHY: an agent that gets those four facts wrong wastes its first three tool calls discovering them.
  State them as bold labels, not prose — they are looked up, not read.
  SHAPE:
    **Storage** is <what, and where>.
    **Working directory** is always <path>.
    **Runtime**: <version>, activated with <command>.
    **Secrets** live in <file>; load them with <command>.
-->

## Where to look next

<!--
  PLACEHOLDER: the routing table — the single most-used part of this file.
  WHAT: one row per task an agent might arrive with, phrased as the agent's own intent ("I need to…"), pointing at exactly one destination.
  WHY: agents arrive with a task, not a topic.
  Indexing by intent rather than by subject is what makes this table get used instead of skipped.
  RULES: every destination must exist.
  A row pointing at a missing file teaches an agent to stop trusting the table.
  Add a row the moment you add a `memory/` file, and delete the row in the commit that deletes the file.
  MARK ONE ROW BOLD as must-read-first, but only if this project has a fact that makes every other answer wrong when it is missed.
  Some projects have none, and inventing one is worse than leaving the table flat.
-->

| I need to… | Go to |
| --- | --- |
| Know which docs this task needs | [`memory/keywords.md`](memory/keywords.md) |
| Know the house rules before editing | [`memory/dos-and-donts.md`](memory/dos-and-donts.md) |
| Write code in one of this project's languages | [`memory/coding-guidelines.md`](memory/coding-guidelines.md) |
| Understand the core decision logic | [`memory/core-mechanics.md`](memory/core-mechanics.md) |
| Run something | [`memory/commands.md`](memory/commands.md) |
| Avoid a known platform or environment trap | [`memory/gotchas.md`](memory/gotchas.md) |
| Check whether an idea was already tried | [`memory/rejected-ideas.md`](memory/rejected-ideas.md) |
| Automate a task I am about to do by hand twice | [`memory/automation-scripts.md`](memory/automation-scripts.md) |
| Find when and why something changed | [`CHANGELOG.md`](CHANGELOG.md) (grep the `*keywords:*` lines) |
| Know what's open right now | [`TODO.md`](TODO.md) |

Full index: [`memory/README.md`](memory/README.md).

## Repository layout

<!--
  PLACEHOLDER: an annotated tree of the real repo.
  WHAT: directories and the files that matter, each with a `←` comment saying what it is FOR.
  Skip anything an agent will never open.
  WHY: this replaces a dozen exploratory `ls` calls, and the annotations carry information a tree cannot — which file is the source of truth, which is generated, which is legacy but still present.
  RULES: annotate the entrypoints, not every file.
  Mark generated artifacts as generated and superseded files as superseded, because an agent cannot tell from the name.
  Keep it current: a stale tree is worse than none, because it is trusted.
-->

```text
<project-root>/
├── AGENTS.md / README.md / CHANGELOG.md / TODO.md
├── memory/                  ← the knowledge base (start at memory/README.md)
├── <secrets-file>           ← not committed; <template-file> is the template
│
├── <entrypoint>             ← what it does
│
└── <package>/
    └── <module>             ← what it does
```

## The rules that matter most

<!--
  PLACEHOLDER: the rules whose violation costs the most in THIS project.
  WHAT: an ordered list, five at most.
  Rules 1-2 below are near-universal and can stay as written; 3, 4 and 5 are yours to earn.
  WHY: a long rule list gets skimmed.
  Five is the budget, and three real rules beat five padded ones.
  The full versions live in `memory/dos-and-donts.md`; this is the extract an agent actually reads.
  SELECTION TEST: a rule belongs here only if breaking it has already cost something real, or would cost something unrecoverable.
-->

1. **Prefer editing over adding**; no premature abstraction, no defensive padding, no compatibility shims.
2. **Long narrative goes in `memory/`**, not in a docstring or in this file.
3. <!-- PLACEHOLDER: the trust rule — the thing in this repo that is routinely read at face value and should not be.
     A number, a config file, a status display, a comment that stopped being true.
     Point at wherever its caveats live. -->
4. <!-- PLACEHOLDER: the evidence rule — what must be true before a finding is acted on, or a change is called done. -->
5. <!-- PLACEHOLDER: the "don't do this to the running system" rule.
     Delete if nothing here runs continuously. -->

Full versions of all of these: [`memory/dos-and-donts.md`](memory/dos-and-donts.md).

## Responding rules — how to report back

<!--
  KEEP THIS SECTION AS WRITTEN unless the owner wants a different report shape.
  It is project-independent: it governs the format of every answer, and the Done / Results / Needs attention / Next / Running skeleton transfers to any project.
  Only rule 2b needs adapting.
  Replace "<the owner>" below with whoever actually reads these answers — a single maintainer, a team, a client.
  The audience is what makes "expensive to read" concrete.
-->

<the owner> reads every answer.
Long ones are expensive to read and bury the decision.
Rules 1-5 are hard; rule 6 is a preference — follow it by default, break it when there is a reason.

**1. Be precise, not verbose.**
Say the thing.
Cut the preamble, the recap of what you were asked, and the narration of what you are about to do.

**1b. Write in ASD-STE100 Simplified Technical English (STE).**
Use short sentences, the active voice, and simple words with one meaning each.
The full rule also covers the docs, the comments and the commit messages, and it is in [`memory/dos-and-donts.md`](memory/dos-and-donts.md).

**2. Use this shape, one paragraph per section, in this order.**
`Running` is one line, not a paragraph.
Anything less important goes *below* it, clearly marked as detail.

| section | content |
| --- | --- |
| **Done** | What you actually did. |
| **Results** | The numbers — **as a table or chart** wherever one fits. |
| **Needs attention** | What is wrong, risky, or awaiting a decision from the owner. Say plainly if there is nothing. |
| **Next** | What you suggest doing, and why that and not something else. |
| **Running** | **One line.** Every background job in flight at the moment of writing, with its progress. `none` if there are none. |

<!--
  PLACEHOLDER (rule 2b): the project's headline metric, and what it must never be replaced by.
  WHAT: name the ONE metric that leads any performance answer, define it, say why it was chosen over the obvious alternative, and describe the failure case it exists to surface that the alternative hides.
  WHY: without this rule an agent leads with whichever number is highest.
  DELETE THIS RULE if the project has no single headline metric.
-->

**2b. `<headline-metric>` leads any performance answer.**

**3. Ask early rather than guessing** when an answer would change what you build.
Do not let that suppress your own proposals — suggest freely, and say which option you would pick.

**4. Keep the session's plan in `TODO.md` §A as you go**, not at the end.
An idea agreed to and not written down is an idea lost.
Add the item the moment it is agreed, with What / How / Why filled in.

**5. Update the docs in the same step as the change**, not later.
[`TODO.md`](TODO.md) and [`CHANGELOG.md`](CHANGELOG.md) always, plus whichever of `memory/` the change touches, plus [`memory/keywords.md`](memory/keywords.md) if you added or removed a doc.
A finding that is not written down did not happen.

**6. Prefer to drain `TODO.md` §A before wrapping up a session.** *(Preference, not a rule.)*
§A is the working queue: put work there as soon as it is agreed — **including work you could do now but do not strictly need now** — and try to finish or re-tier it before you stop.
Items legitimately stay in §A when they are owned by someone else, blocked on an answer, or simply still queued.
The point is that §A reflects reality at session end, not that it is empty.

## Internal rules — how to work

Separate from the responding rules above: these govern what you do, not what you say.
Each is earned by a specific failure in this repo — the cost is in the "because" clause, and it is not hypothetical.

<!--
  HOW TO USE THIS SECTION: the FORMAT is the transferable part — a directive sentence, then a "*Because:*" clause naming the real incident that produced it.
  Never write a rule here without its incident.
  A rule with no cost attached gets rationalized away by the next agent under time pressure.
  I1 and I2 below are inherited defaults that hold in most repos; everything from I3 on should be this project's own.
  Add a rule the first time something goes wrong, not in advance.
  A rule invented in advance has no incident, and will read as noise.
-->

**I1. Stage explicit paths, never `git add -A`.**
*Because:* other sessions may share this working tree, and `-A` sweeps a parallel session's uncommitted work into an unrelated commit.
<!-- Inherited default — replace the "because" with this repo's own incident the first time it bites here. -->

**I2. Never truncate output you have not read.**
Redirect to a file, then read the file.
*Because:* a `tail -80` on a long run discards the headline results, which then have to be reconstructed from secondary output — if they can be at all.
<!-- Inherited default — replace the "because" with this repo's own incident the first time it bites here. -->

<!-- PLACEHOLDER (I3, I4, …): this project's own earned rules, in the same shape. -->
