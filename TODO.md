# TODO — work queue, in tiers by when the work can occur

**Only open work.**
Settled decisions are in [`CHANGELOG.md`](CHANGELOG.md) for what was done, with the evidence.
Decisions not to do something are in [`memory/rejected-ideas.md`](memory/rejected-ideas.md), also with the evidence.

Each item gives **What / How / Why**, so that a later agent can act on it without the conversation that produced it.
If you add an item and cannot write all three, the item is not ready yet.

A closed item leaves this file when `CHANGELOG.md` has its entry — see reply rule 4b in [`AGENTS.md`](AGENTS.md).
Nobody renumbers the items, so the gaps in the numbers are intentional.

## The tiers

<!--
  KEEP THE TIER SYSTEM.
  It is the part of this file that you keep in a new project.
  The tiers sort the items by WHEN they can occur, not by priority, and that is the important part.
  "Important, but blocked until a date" and "small, and possible now" are different queues, and if you mix them, both become useless.
  CHANGE §B: it is the tier for work that waits for one costly event that occurs rarely.
  That event can be a migration, a release, a new index, new hardware, a time window from a customer, or a new training run.
  Name it in the heading ("§B UPON <EVENT>"), so that each item is filed by its trigger.
  DELETE a tier only if it is empty by its nature, not only empty today.
-->

| Tier | Meaning |
| --- | --- |
| ⚠️ NOT DEPLOYED | A state, not work. What is in the repository but has no effect in production. |
| §A NOW | Possible in this session or in the next few days. |
| §B UPON \<EVENT\> | Held on purpose. `<EVENT>` is a large effort that occurs rarely; the items wait for it, so that nobody does it twice. |
| §C BLOCKED | Effort cannot move it. It waits for time to pass, or for data that nobody records yet. |
| §D LATER | Not blocked and understood, but not worth the time now. |
| §E PROJECT EVOLUTION | Changes of direction, not tasks. A decision is necessary before it becomes work. |

<!--
  PLACEHOLDER: a `Started <date>.` line, and a `Restructured <date>.` line each time that the tiers themselves change.
  WHY: the dates show the age of the queue, so a reader sees at once if "NOW" means this week or the last quarter.
-->

---

## ⚠️ In the repository but NOT deployed

<!--
  PLACEHOLDER: the difference between what the repository says and what production does.
  WHAT: one row for each change that is merged but not deployed.
  Give the change, its file, and its effect ON PRODUCTION after the deploy, not what it does in general.
  WHY: this is the most valuable section of the file, and most projects do not have it.
  Without it, every agent reads the code as a description of the running system, and it reports wrong behavior with confidence.
  The sentence under the heading below is the important warning: keep it.
  ALSO PUT HERE the production state that no code change shows: an environment variable on the server, a safe-mode flag, a manual override.
  These facts surprise people.
  CLEAR THIS SECTION at each deploy, in the same commit as the deploy note.
  An out-of-date entry here is worse than an empty section.
  DELETE THIS SECTION if the repository is the deployment, or if nothing is deployed.
-->

Nobody deployed the system again after these changes.
Each change here has no effect in production until the next deploy, so **do not read the code as a description of the running system.**

| Change | File | Effect in production after the deploy |
| --- | --- | --- |
| <!-- change --> | <!-- file --> | <!-- what actually changes, with the size of the change --> |

---

## §A NOW

<!--
  PLACEHOLDER: the work queue.
  WHAT: the items that are possible now.
  Add an item WHEN it is agreed, not at the end of the session — see the reply rules in `AGENTS.md`.
  WHY: §A is the part of this file that changes every day.
  If it is correct, a new agent knows exactly what to do next; if it shows only wishes, nobody trusts any tier.
-->

<!--
  A CLOSED ITEM: delete it in the commit that adds its entry to `CHANGELOG.md`, and keep its number unused.
  The entry is the pointer, so this file keeps no table of closed items.
  NOTE: a negative result is as valuable as a positive result, and it must go to `memory/rejected-ideas.md`; if not, somebody proposes it again within weeks.
-->

<!--
  THE REVIEW ITEM: when the other work of §A is done, add this item, with the next free number.
  The reason for a rejection can stop being true, and nobody checks it unless an item asks for it.

    ### A<n>. Review the rejected ideas

    **What.**  Read each entry of `memory/rejected-ideas.md` again, oldest first, and check its reasons against the project now.
    **How.**   For each entry, check if its "What would reopen it" condition is true now.
               Also check if its measurement used a tool, a data set or a code path that changed since.
               An entry whose reason still holds stays as it is.
               An idea whose reason is gone becomes a new item with What / How / Why, and the test of the idea runs again.
    **Why.**   A rejection is valid only for the evidence of its date, and the dates of the entries show how old that evidence is.
-->

### A1. \<short imperative title\>

<!--
  THE ITEM FORMAT — this is the part that you keep in a new project; use it for every item in every tier:

    **What.**  The change, with enough detail to start without a question.
    **How.**   The commands, the files, or the method.
               A command on one line is better than a paragraph of description.
    **Why.**   What it gives, and what goes wrong if nobody does it.
               Give the measurement or the observation that caused the item.

  Optional, and useful when true:
    - the acceptance test ("done when X reports Y")
    - the prediction, written before the work, if this item is an experiment
    - the blocker or the dependency ("must follow B4")
    - a status line in bold capitals when the state changes (**DEPLOYED <date>**, **BLOCKED ON <thing>**), which is faster to read than prose

  WHY THIS FORMAT: the agent that takes this item does not remember the conversation that produced it.
  "What" alone gives a wrong implementation, and "Why" alone gives no action.
  An item needs all three.
-->

**What.** <!-- ... -->

**How.** <!-- ... -->

**Why.** <!-- ... -->

---

## §B UPON \<EVENT\>

<!--
  PLACEHOLDER: work that waits on purpose for one costly event that occurs rarely.
  Name the event in the heading, and say in one line why it is costly: that is the reason to hold any work at all.
  ORDER THE ITEMS BY DEPENDENCY, not by importance.
  The items that must come before the event come first, then the items that use its output.
  When the event occurs, people do the items in sequence, and a wrong order means that they do the work twice.
-->

---

## §C BLOCKED — waiting for time or data

<!--
  PLACEHOLDER: items that effort cannot move.
  EACH ITEM MUST GIVE ITS UNBLOCK CONDITION as something that you can observe.
  For example: a date, a sample count, a released version of a dependency, or a decision from a named person.
  WHY: without a condition that you can observe, an item stays here forever, and the tier fills with dead items.
  "Needs more data" is not a condition; "needs approximately 18 more days to get n=2,500" is a condition.
  ALSO PUT HERE the parameters or the behaviors that the current tools CANNOT check, in clear words.
  The fact that nobody can check something is a finding too, and it stops the next agent from spending a day on it.
-->

---

## §D LATER

<!--
  PLACEHOLDER: items that are understood and not blocked, but not worth the time now.
  Keep the What / How / Why all the same.
  An item without them is not postponed, it is forgotten.
  Say what would move it to §A.
-->

---

## §E PROJECT EVOLUTION

<!--
  PLACEHOLDER: changes of direction that need a decision before they become work.
  WHAT: the proposed change of direction, the evidence that would justify it, and its cost.
  These are not tasks, and nobody must start them as tasks.
  WHY: "decide if we do this at all" and "do this" are different steps.
  When they stay separate, no agent starts half of a strategic change that nobody agreed to.
  Each item ends with the question that the owner must answer.
  An item that needs more than one paragraph links to its temp doc, `docs/<NAME>.temp.md`, with the status `not agreed` — see `memory/dos-and-donts.md`.
-->
