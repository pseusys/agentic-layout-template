# Knowledge base

*keywords:* memory, knowledge base, index, growing memory, new doc

Everything that would otherwise inflate `AGENTS.md`, `CHANGELOG.md` or a code docstring.
Start with [`../AGENTS.md`](../AGENTS.md) for orientation; come here for depth.

<!--
  THIS FILE IS THE INDEX.
  Its job is routing, not content — one line per file, saying what is IN it, not what it is called.
  RULES:
    - Every file in `memory/` appears in exactly one group below.
    - The "What's in it" column names the specific things the file answers, so a reader can tell from here whether it is the right file.
      "Details about the data" is a wasted row; "what one row is, in what units, and what a rebuild invalidates" is a useful one.
    - Delete rows for files you delete.
      A link to a missing file teaches every future agent that this index cannot be trusted.
    - Adding a file means three edits in one commit: the file, a row here, and a row in `keywords.md`.
  KEEP THE GROUPS SEPARATE.
  Mixing decision records with how-it-works docs is what makes knowledge bases rot.
  Rename the groups if this project's natural split differs; keep the split.
-->

## Rules and routing

| File | What's in it |
| --- | --- |
| [`keywords.md`](keywords.md) | Which document to read when, keyed by the words that appear in a request. |
| [`dos-and-donts.md`](dos-and-donts.md) | House rules: workflow, doc conventions, evidence standards, what to re-run after a change. |
| [`coding-guidelines.md`](coding-guidelines.md) | How code is written here, per language, and the linter and config that enforce each set. |
| [`gotchas.md`](gotchas.md) | Platform and environment traps that have cost real debugging time. |

## The system

| File | What's in it |
| --- | --- |
| [`core-mechanics.md`](core-mechanics.md) | <!-- PLACEHOLDER: how the central decision or transformation is made, end to end, plus which file is the source of truth for behavior. --> |
| [`commands.md`](commands.md) | Every routine invocation, with the flags actually used, in pipeline order. |

## Tooling and operations

| File | What's in it |
| --- | --- |
| [`automation-scripts.md`](automation-scripts.md) | When to write a script instead of repeating a task, and the rules those scripts follow. |
| [`scripts/`](scripts/) | The scripts themselves. Start with `verify_memory.py`. |

## Decisions and history

| File | What's in it |
| --- | --- |
| [`rejected-ideas.md`](rejected-ideas.md) | Tested and rejected, with what would be needed to reopen. Check here before proposing. |
| [`changelog-archive/`](changelog-archive/) | Frozen `CHANGELOG-v*.md` from past releases. Grep here when a search of the live changelog turns up nothing. |

Step-by-step history for the current release is in [`../CHANGELOG.md`](../CHANGELOG.md).
Open work is in [`../TODO.md`](../TODO.md).

---

## Growing this knowledge base

The files above are the seed set.
Every project earns all of them, and none of them assumes anything about the domain.
**Everything else is created when it is needed, not before.**

There are no template files waiting to be filled in.
A stub still appears in this index and still gets opened, which teaches that the index is padding.

### When a fact earns a new file

A new file is justified when **all three** are true:

1. The fact is durable — it describes how things *are*, not what happened.
   What happened goes in `CHANGELOG.md`; what is open goes in `TODO.md`.
2. It has been re-derived twice, or cost more than an hour once.
3. It does not fit an existing file's scope.

Until all three hold, put it in the closest existing file — usually `gotchas.md` or `core-mechanics.md`.
Most projects run for months on the seed set alone.

### Files projects commonly grow into

Not a checklist: each row is a trigger that may never fire here.
When one does, create the file, answer the question in the third column, and add its rows to this index and to `keywords.md`.

| Create | When | The question it must answer |
| --- | --- | --- |
| `data-model.md` | The project owns persistent data an agent could misread. | What is one record, in what units, and what does a rebuild invalidate? |
| `parameters.md` | Tunables outgrow the table in `core-mechanics.md`, or any live value differs from the repo default. | What is this set to right now, and where is that value read? |
| `interpreting-evaluation.md` | Success is a number, and that number is optimistic in ways the number itself cannot show. | By how much should I discount this figure, and why? |
| `performance-log.md` | That number is recorded repeatedly and rows get compared to each other. | Is this getting better or worse, and what moved it? |
| `<tool-name>.md` | One script of your own carries the analysis and has flags that change *what is measured*. | Which invocation answers my question, and what does its output not include? |
| `external-apis.md` | One provider has produced more than a couple of surprises. | What does this service do that its own documentation does not say? |
| `regenerating-artifacts.md` | A committed file is build output rather than source. | Which command rebuilds it, and what must match production for the result to be valid? |
| `<subsystem>.md` | Explaining one component takes more than a paragraph **and** it can fail independently of the core mechanics. | What states does it have, and what does it do that nobody would infer from the code? |
| `deployment.md` | Anything reaches an environment you do not edit directly. | What is the one deploy command, and what fails silently? |
| `invalidation-plan.md` | The project has been re-validated end to end by hand at least once. | Given what changed, what has to be re-run, and what proves it passed? |
| `experiments/<YYYY-MM>-<slug>.md` | You are about to run something you want to come out a particular way. | What did I predict, and what will I do with each possible outcome? |

The last row matters most: a decision rule written after seeing the result is the rule that result satisfies.

### Conventions every file here follows

- **A `*keywords:*` line** directly under the title, holding the symbols someone would grep.
  Same convention as `CHANGELOG.md`, so one search covers both.
- **Present tense only.**
  Dates and history belong in `CHANGELOG.md`.
- **Every rule carries its incident**, in a `*Because:*` clause.
- **Short.**
  One precise sentence beats three thorough ones.
  Give a rule its reason only where the reason changes what someone does; cut restatements, second examples and closing aphorisms.
  When a file grows, look for what to delete before what to add.
- **One sentence per line**, and the rest of the markdown conventions in [`dos-and-donts.md`](dos-and-donts.md).
- **Rows in this index and in `keywords.md`**, added in the same commit as the file.

### When to split a file

Split when two of its sections answer questions asked by different people at different times.
Length alone is a weak signal; two audiences is a strong one.
Past roughly 150 lines, look for the cut — or for the padding.

### When to delete a file

If a file has been empty, or unopened, for a month, delete it and its two index rows.
Git has the history, and the criteria above will tell you if it is earned again.
