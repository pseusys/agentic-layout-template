# AGENTS.md — orientation for AI coding assistants

Read this file first, then follow a pointer.
The details are in [`memory/`](memory/README.md), not here: this file is the map.

## Before you start

Do not read all the docs in each session, and do not read none of them.
Read the docs that the task needs, before you act and not after:

- **Compare the request with [`memory/keywords.md`](memory/keywords.md)**, and open the docs that it names.
- **Before you propose an idea**, search [`memory/rejected-ideas.md`](memory/rejected-ideas.md) with grep.
  One search costs less than one investigation.
- **Before you debug a problem in the environment** (encoding, paths, the shell, a library that does not import), read [`memory/gotchas.md`](memory/gotchas.md).
- **Before you run a command that you invented**, look in [`memory/commands.md`](memory/commands.md) for the command that exists.
- **Before you say that a change is complete**, read the evidence rules in [`memory/dos-and-donts.md`](memory/dos-and-donts.md) again.
- **After a restart of the session**, read the progress file of each long job and the list of running processes before you act.

## Development routine

Each feature goes through these steps, in this order.
If you skip a step, say so and give the reason: a skipped step is a decision, not a default.

<!--
  The agent tools of this project can have an equivalent workflow, for example a plugin with brainstorm, plan, execute and finish steps.
  If they have one, refer to it here.
  Give its name and how to start it, then delete steps 1-9.
  Keep one routine in one place.
  If two copies of a routine exist, they become different when someone changes only one of them.
-->

1. **Plan.**
   If a question changes the design, do not invent an answer: write the question in the plan.
2. **Show the plan and wait** until the user confirms it.
   Nobody agreed to a plan that nobody saw.
3. **Write the tests first**, so that they fail before the implementation exists.
   A test that you write after the implementation tests the implementation, not the requirement.
4. **Implement**, by the rules in [`memory/coding-guidelines.md`](memory/coding-guidelines.md).
5. **Find what the change made out of date**: builds, generated files, trained models, caches, and the components that use the changed code.
   Also find the tests that cover all of them.
   Write this list before you run a command, so that you see the items that you would skip otherwise.
6. **Do the fast items on the list now, and put the slow items in a queue.**
   A long or costly item, or an item that you cannot undo, becomes a `TODO.md` item with What / How / Why.
   Put it in the tier that matches when it can occur.
7. **Run the tests.**
8. **Run the linters** for each language that the change touched — see the linter table in [`memory/coding-guidelines.md`](memory/coding-guidelines.md).
9. **Report** in the shape below.
   Name the feature, the new tests and their results, and the items from step 5 that you did, with their results.
   Also name the items that you put in the queue and where, and the changes to `TODO.md`.

Update the documentation in the same step as the change, not after step 9.
A concept that is not settled yet, for example a table that fills as runs report, gets a temp doc, `docs/<NAME>.temp.md`.
Its rules are in [`memory/dos-and-donts.md`](memory/dos-and-donts.md), and nothing permanent links to it.

## What this is

<!--
  PLACEHOLDER: what the project is, as a numbered pipeline.
  WHAT: 3-5 numbered steps, one for each stage of the system, in the order in which they run.
  Then give the environment facts that an agent needs before it runs a command.
  These facts are the storage layer, the working directory, the runtime, the secrets and the platforms.
  Also give how to activate the runtime and how to load the secrets.
  WHY: an agent that does not know these five facts uses its first three tool calls to find them.
  Write them as bold labels, not as prose, because an agent looks them up and does not read them in order.
  SHAPE:
    **Storage** is <what, and where>.
    **Working directory** is always <a path relative to the repository root, never an absolute path of one machine>.
    **Runtime**: <version>, activated with <command>.
    **Secrets** are in <file>; load them with <command>.
    **Platforms**: <the target platforms>; a test runs now on <the platforms that a test covers>.
  ALSO a status line, above the pipeline: `**Status:** <the state>.`
  For example: in development, live, paused, or closed.
  The line has no date: `CHANGELOG.md` has the date of each change of the state.
  WHY: an agent reads the code as a description of a running system, unless the first lines say something different.
  When the project stops, the status line points to `memory/project-outcomes.md`, from the growth table in `memory/README.md`.
  It also names each deleted path that older docs still name, because those docs do not say that the path is gone.
-->

## Where to look next

<!--
  PLACEHOLDER: the routing table, which is the part of this file that agents use most.
  WHAT: one row for each task that an agent can bring, written as the intent of the agent ("I need to…"), with exactly one destination.
  WHY: an agent starts with a task, not with a topic.
  The table is indexed by intent, not by subject, so agents use it and do not skip it.
  RULES: each destination must exist.
  A row that points to a missing file teaches an agent to stop trusting the table.
  Add a row when you add a `memory/` file, and delete the row in the commit that deletes the file.
  MAKE ONE ROW BOLD as "read this first" only for a fact that makes every other answer wrong when an agent does not know it.
  Some projects have no such fact, and an invented one is worse than a table with no bold row.
-->

| I need to… | Go to |
| --- | --- |
| Know which docs this task needs | [`memory/keywords.md`](memory/keywords.md) |
| Know the house rules before I edit | [`memory/dos-and-donts.md`](memory/dos-and-donts.md) |
| Write code in one of the languages of this project | [`memory/coding-guidelines.md`](memory/coding-guidelines.md) |
| Understand the core decision logic | [`memory/core-mechanics.md`](memory/core-mechanics.md) |
| Run something | [`memory/commands.md`](memory/commands.md) |
| Avoid a known problem of the platform or the environment | [`memory/gotchas.md`](memory/gotchas.md) |
| Check if somebody already tried an idea | [`memory/rejected-ideas.md`](memory/rejected-ideas.md) |
| Automate a task that I am about to do by hand for the second time | [`memory/automation-scripts.md`](memory/automation-scripts.md) |
| Find when and why something changed | [`CHANGELOG.md`](CHANGELOG.md) (search the `*keywords:*` lines with grep) |
| Know the open work now | [`TODO.md`](TODO.md) |

Full index: [`memory/README.md`](memory/README.md).

## Repository layout

<!--
  PLACEHOLDER: a tree of the real repository, with notes.
  WHAT: the directories and the important files, each with a `←` note that says what it is FOR.
  Do not include files that an agent will never open.
  WHY: this tree replaces many `ls` calls.
  The notes also show what a tree cannot show: the primary source, the generated files, and the old files that are still present.
  RULES: write notes for the entry points, not for every file.
  Mark generated files as generated and replaced files as replaced, because an agent cannot see this from the name.
  Keep the tree up to date: an out-of-date tree is worse than no tree, because agents trust it.
-->

```text
<project-root>/
├── AGENTS.md / README.md / CHANGELOG.md / TODO.md
├── memory/                  ← the knowledge base (start at memory/README.md)
├── docs/*.temp.md           ← temp docs: concepts that are not settled; deleted when they settle
├── <secrets-file>           ← not committed; <template-file> is the template
│
├── <entrypoint>             ← what it does
│
└── <package>/
    └── <module>             ← what it does
```

## The rules that matter most

<!--
  PLACEHOLDER: the rules that cost the most when somebody breaks them in THIS project.
  WHAT: an ordered list of ten rules or fewer.
  Rules 1-5 below apply to almost every project and can stay as they are; rules 6-10 must come from this project.
  Delete each slot that this project does not fill.
  WHY: agents read a long list of rules too quickly.
  The limit is ten, and three real rules are better than ten weak ones.
  The full versions are in `memory/dos-and-donts.md`; this list is the part that an agent reads.
  SELECTION TEST: a rule goes here only if a break of it already caused a real cost, or can cause a permanent cost.
-->

1. **Edit before you add**: no early abstraction, no defensive code, no compatibility shims.
2. **Long explanations go in `memory/`**, not in a docstring or in this file.
3. **Each long job can stop and resume**: it saves its state, stops cleanly on a signal, and the next run continues from the saved state.
4. **The repository is about the work only**: no private details of a person, no quotes from a conversation, and no details of one machine.
5. **Write portable code, and support only the platforms that a test runs on.**
   Mark each part that depends on a platform, and give each port a `TODO.md` item — see [`memory/coding-guidelines.md`](memory/coding-guidelines.md).
6. <!-- PLACEHOLDER: the trust rule — the thing in this repository that people often accept as true, but must not.
     A number, a config file, a status display, or a comment that is no longer true.
     Refer to the place that gives its limits. -->
7. <!-- PLACEHOLDER: the evidence rule — what must be true before somebody acts on a finding, or says that a change is complete. -->
8. <!-- PLACEHOLDER: the rule about what you must not do to the running system.
     Delete it if nothing here runs all the time. -->
9. <!-- PLACEHOLDER: a rule of this project, or delete this slot. -->
10. <!-- PLACEHOLDER: a rule of this project, or delete this slot. -->

The full versions of these rules are in [`memory/dos-and-donts.md`](memory/dos-and-donts.md).

## Reply rules — how to report back

<!--
  KEEP THIS SECTION AS IT IS, unless the owner wants a different report shape.
  It does not depend on the project: it controls the format of every answer.
  The Done / Results / Needs attention / Next / Running shape works in any project.
  Only rule 2b needs a change.
  Replace "<the owner>" below with the person or the group that reads these answers: one maintainer, a team or a client.
  When you know the reader, "costly to read" has a real meaning.
-->

<the owner> reads every answer.
A long answer costs time to read, and it hides the decision.
Rules 1-5 are hard rules.
Rule 6 is a preference: follow it by default, and break it only for a reason.

**1. Be precise, not long.**
Say the result.
Do not write an introduction, a summary of the request, or a description of what you will do next.

**1b. Write in ASD-STE100 Simplified Technical English (STE).**
Use short sentences, the active voice, and simple words with one meaning each.
The full rule also covers the docs, the comments and the commit messages, and it is in [`memory/dos-and-donts.md`](memory/dos-and-donts.md).

**2. Use this shape, with one paragraph for each section, in this order.**
`Running` is one line, not a paragraph.
Put less important text *below* it, and mark it clearly as detail.

| section | content |
| --- | --- |
| **Done** | What you did. |
| **Results** | The numbers, **as a table or a chart** where one fits. |
| **Needs attention** | What is wrong, what has a risk, and what needs a decision from the owner. If there is nothing, say so. |
| **Next** | What you suggest, and why you suggest it and not an alternative. |
| **Running** | **One line.** Every background job that runs when you write, with its progress, `now` (the time of the reading) and `next` (the time of the next scheduled check, never a guessed end). A job of a few minutes needs no times. `none` if there are none. |

<!--
  PLACEHOLDER (rule 2b): the main metric of the project, and what must never replace it.
  WHAT: name the ONE metric that comes first in every performance answer, and define it.
  Say why it is better than the obvious alternative, and describe the failure that it shows and the alternative hides.
  WHY: without this rule, an agent starts with the highest number.
  DELETE THIS RULE if the project has no single main metric.
-->

**2b. `<headline-metric>` comes first in every performance answer.**

**3. Ask early, and do not guess**, when an answer changes what you build.
Continue to make your own proposals: suggest options, and say which option you would choose.

**4. Keep the plan of the session in `TODO.md` §A while you work**, not at the end.
If nobody writes down an agreed idea, it is lost.
Add the item when it is agreed, with What / How / Why.

**4b. Delete a closed `TODO.md` item when `CHANGELOG.md` has its entry.**
`TODO.md` is the queue and `CHANGELOG.md` is the record, so a closed item that stays is a second copy that becomes out of date.
Before you delete the item, move each finding that the entry does not hold to the doc where it belongs.
Never renumber the items, so that a number means the same item in each commit.
An item number occurs only in `TODO.md`, `CHANGELOG.md`, commit messages and `*keywords:*` lines.
Code, docs, `memory/` and file names give the name of the thing, not its number, so that a reader does not need the queue.

**5. Update the docs in the same step as the change**, not later.
Always update [`TODO.md`](TODO.md) and [`CHANGELOG.md`](CHANGELOG.md).
Also update the `memory/` docs that the change affects, and [`memory/keywords.md`](memory/keywords.md) if you added or removed a doc.
A finding that nobody wrote down does not exist.

**6. Try to empty `TODO.md` §A before you end a session.** *(A preference, not a rule.)*
§A is the work queue.
Put work there when it is agreed, **also work that you can do now but do not need now**.
Before you stop, try to finish each item or move it to another tier.
An item can stay in §A when somebody else owns it, when it waits for an answer, or when it is only in the queue.
At the end of the session, §A must show the real state; it does not have to be empty.
When the other work of §A is done, add the item that reviews [`memory/rejected-ideas.md`](memory/rejected-ideas.md); its text is in §A of [`TODO.md`](TODO.md).

## Internal rules — how to work

These rules are different from the reply rules above: they control what you do, not what you say.
Each rule comes from a real failure in this repository, and its "because" clause gives the cost.

<!--
  HOW TO USE THIS SECTION: the FORMAT is the part that you keep in a new project.
  The format is a rule, then a "*Because:*" clause that names the real incident that caused it.
  Do not write a rule here without its incident.
  If a rule has no cost, the next agent ignores it when it has little time.
  I1 and I2 below are defaults that apply in most repositories; each rule from I3 must come from this project.
  Add a rule the first time that something goes wrong, not before.
  A rule that you write before an incident has no incident, and agents read it as noise.
-->

**I1. Stage explicit paths, and never use `git add -A`.**
*Because:* other sessions can share this working tree, and `-A` adds the uncommitted work of a parallel session to an unrelated commit.
<!-- A default from the template: when this rule first prevents a real problem here, replace the "because" with that incident. -->

**I2. Never cut output that you did not read.**
Send the output to a file, then read the file.
*Because:* a `tail -80` on a long run removes the main results.
Then somebody must reconstruct them from other output, if that is possible at all.
<!-- A default from the template: when this rule first prevents a real problem here, replace the "because" with that incident. -->

<!-- PLACEHOLDER (I3, I4, …): the rules that come from incidents in this project, in the same shape. -->
