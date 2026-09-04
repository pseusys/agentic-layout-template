# TODO — work queue, tiered by when it can happen

**Open work only.**
Settled decisions live in [`CHANGELOG.md`](CHANGELOG.md) for what was done, and in [`memory/rejected-ideas.md`](memory/rejected-ideas.md) for what was deliberately not done, both with the evidence.

Every item states **What / How / Why** so a future agent can act on it cold, without reconstructing the reasoning.
If you add an item and cannot fill in all three, it is not ready to be an item yet.

## The tiers

<!--
  KEEP THE TIER SYSTEM.
  It is the part of this file that transfers.
  The tiers sort by WHEN an item can happen, not by priority, and that is the whole point.
  "Important but blocked on elapsed time" and "trivial and doable now" are different queues, and mixing them makes both unusable.
  ADAPT §B: it is the "batched behind one expensive, infrequent event" tier.
  That event may be a migration, a release cut, a re-index, a hardware refresh, a customer window, a retrain.
  Name it in the heading — "§B UPON <EVENT>" — so items are filed by trigger.
  DELETE a tier only if it is genuinely empty by construction, not merely empty today.
-->

| Tier | Meaning |
| --- | --- |
| ⚠️ NOT DEPLOYED | State, not work. What is in the repo but inert in production. |
| §A NOW | Actionable this session or in the next few days. |
| §B UPON \<EVENT\> | Held deliberately. `<EVENT>` is a major, infrequent effort; batching avoids doing it twice. |
| §C BLOCKED | Cannot progress by effort. Waiting on elapsed time, or on data nobody records yet. |
| §D LATER | Unblocked and understood, just not worth the cycles now. |
| §E PROJECT EVOLUTION | Direction changes, not tasks. Needs a decision before it becomes work. |

<!--
  PLACEHOLDER: a `Started <date>.` line, and a `Restructured <date>.` line each time the tiering itself changes.
  WHY: it dates the queue, so a reader can tell at a glance whether "NOW" means this week or last quarter.
-->

---

## ⚠️ In the repo but NOT deployed

<!--
  PLACEHOLDER: the gap between what the repo says and what production does.
  WHAT: one row per merged-but-not-deployed change — the change, the file it lives in, and its effect ON PRODUCTION once deployed, not what it does in the abstract.
  WHY: this is the highest-value section in the file and the one most projects lack.
  Without it, every agent reads the code as a description of the running system and reports confidently wrong behavior.
  The header sentence below is the load-bearing warning; keep it.
  ALSO PUT HERE production-only state that no code change will reveal — an environment variable set on the server, a safe-mode flag, a manual override.
  Those are the ones that surprise people.
  CLEAR THIS SECTION on every deploy, in the same commit as the deploy note.
  A stale entry here is worse than an empty section.
  DELETE THIS SECTION if the repo is the deployment, or if nothing is deployed at all.
-->

The system has not been redeployed since these landed.
Anything here is inert in production until a deploy happens — **do not read the code as describing the running system.**

| Change | File | Production effect when deployed |
| --- | --- | --- |
| <!-- change --> | <!-- file --> | <!-- what actually changes, with the magnitude --> |

---

## §A NOW

<!--
  PLACEHOLDER: the working queue.
  WHAT: items actionable now.
  Add an item the MOMENT it is agreed, not at the end of the session — see the responding rules in `AGENTS.md`.
  WHY: §A is the file's live surface.
  If it is accurate, an agent joining cold knows exactly what to pick up; if it is aspirational, nobody trusts any tier.
-->

<!--
  OPTIONAL SUB-SECTION: "Completed and drained (<date range>)".
  WHAT: a table of items that left §A — what it was, the outcome in one phrase including "closed negative" and "rejected" outcomes, and WHERE it is written up.
  WHY: this file holds open questions only, so a finished item must leave.
  But deleting it outright loses the pointer, and the next agent re-proposes it.
  The drained table is a pointer, not a record: one line, then gone at the next restructure.
  NOTE: a closed-negative outcome is as valuable as a positive one and must reach `memory/rejected-ideas.md`, or it will be re-proposed within weeks.
-->

### A1. \<short imperative title\>

<!--
  THE ITEM FORMAT — this is the transferable part, use it for every item in every tier:

    **What.**  The change, concretely enough to start without asking.
    **How.**   The commands, files, or method.
               A one-line invocation beats a paragraph of description.
    **Why.**   What it buys, and what goes wrong if it is skipped.
               Include the measurement or observation that motivated it.

  Optional, and worth adding when true:
    - the acceptance test ("done when X reports Y")
    - the prediction, written down in advance, if this item is an experiment
    - the blocker or dependency ("must follow B4")
    - a status line in bold caps when state changes (**DEPLOYED <date>**, **BLOCKED ON <thing>**), which is cheaper to scan than prose

  WHY THIS FORMAT: an agent picking this up has no memory of the conversation that produced it.
  "What" alone produces a wrong implementation; "Why" alone produces no action.
  All three, or it is not an item.
-->

**What.** <!-- ... -->

**How.** <!-- ... -->

**Why.** <!-- ... -->

---

## §B UPON \<EVENT\>

<!--
  PLACEHOLDER: work deliberately batched behind one expensive, infrequent event.
  Name the event in the heading, and say in one line what makes it expensive — that is the justification for holding anything at all.
  ORDER THE ITEMS BY DEPENDENCY, not by importance.
  Items that must precede the event's execution come first, then items that run against its output.
  When the event finally happens it is executed as a sequence, and getting the order wrong means doing it twice.
-->

---

## §C BLOCKED — waiting on time or data

<!--
  PLACEHOLDER: items that cannot be advanced by effort.
  EACH ITEM MUST STATE ITS UNBLOCK CONDITION as something observable — a date, a sample count, a released dependency version, a decision from a named person.
  WHY: without an observable condition an item stays here forever and the tier becomes a graveyard.
  "Needs more data" is not a condition; "needs roughly 18 more days to reach n=2,500" is.
  ALSO PUT HERE parameters or behaviors that CANNOT be validated with current tooling, stated plainly.
  Knowing something is unvalidatable is itself a finding, and it stops the next agent spending a day on it.
-->

---

## §D LATER

<!--
  PLACEHOLDER: understood, unblocked, not worth the cycles now.
  Keep the What / How / Why anyway.
  An item without them is not deferred, it is forgotten.
  Say what would promote it to §A.
-->

---

## §E PROJECT EVOLUTION

<!--
  PLACEHOLDER: direction changes that need a decision before they become work.
  WHAT: the proposed change of direction, what evidence would justify it, and what it would cost.
  These are not tasks and must not be picked up as tasks.
  WHY: separating "decide whether to do this at all" from "do this" keeps an agent from half-implementing a strategic change that was never agreed to.
  Each item should end with the question the owner actually has to answer.
-->
