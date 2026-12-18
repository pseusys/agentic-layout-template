# Knowledge base

*keywords:* memory, knowledge base, index, growing memory, new doc

This directory holds each fact that would otherwise make `AGENTS.md`, `CHANGELOG.md` or a code docstring too long.
Start with [`../AGENTS.md`](../AGENTS.md) for the orientation, and come here for the details.

<!--
  THIS FILE IS THE INDEX.
  Its job is to send the reader to a file, not to hold content.
  It has one line for each file, which says what is IN the file, not what its name is.
  RULES:
    - Each file in `memory/` is in exactly one group below.
    - The "What it contains" column names the questions that the file answers.
      Then a reader can see here if it is the correct file.
      "Details about the data" is a useless row.
      "What one row is, in which units, and what a rebuild makes out of date" is a useful row.
    - Delete the rows of the files that you delete.
      A link to a missing file teaches every later agent that it cannot trust this index.
    - A new file needs three edits in one commit: the file, a row here, and a row in `keywords.md`.
  KEEP THE GROUPS SEPARATE.
  If decision records and how-it-works docs mix, the knowledge base becomes useless.
  Rename the groups if this project has a different natural split, but keep a split.
-->

## Rules and routing

| File | What it contains |
| --- | --- |
| [`keywords.md`](keywords.md) | Which document to read and when, sorted by the words that occur in a request. |
| [`dos-and-donts.md`](dos-and-donts.md) | House rules: the workflow, the doc rules, the evidence standards, and what to run again after a change. |
| [`coding-guidelines.md`](coding-guidelines.md) | How code is written here, for each language, and the linter and the config that enforce each set of rules. |
| [`gotchas.md`](gotchas.md) | Problems of the platform and the environment that already cost real debug time. |

## The system

| File | What it contains |
| --- | --- |
| [`core-mechanics.md`](core-mechanics.md) | <!-- PLACEHOLDER: how the central decision or transformation is made, from start to end, and which file is the primary source for the behavior. --> |
| [`commands.md`](commands.md) | Each routine command, with the flags that people actually use, in the order of the pipeline. |

## Tools and operations

| File | What it contains |
| --- | --- |
| [`automation-scripts.md`](automation-scripts.md) | When to write a script instead of a repeated task, and the rules for those scripts. |
| [`scripts/`](scripts/) | The scripts themselves. Start with `verify_memory.py`. |

## Decisions and history

| File | What it contains |
| --- | --- |
| [`rejected-ideas.md`](rejected-ideas.md) | Ideas that were tested and rejected, with what is necessary to open them again. Look here before you propose an idea. |
| [`changelog-archive/`](changelog-archive/) | The frozen `CHANGELOG-v*.md` files of earlier releases. Search here when a search of the current changelog finds nothing. |

The history of the current release, step by step, is in [`../CHANGELOG.md`](../CHANGELOG.md).
The open work is in [`../TODO.md`](../TODO.md).

---

## How this knowledge base grows

The files above are the seed set.
Every project needs all of them, and none of them expects anything about the domain.
**Create every other file when it is necessary, not before.**

There are no template files that wait for content.
A stub is in this index, and agents open it, so it teaches them that the index contains empty files.

### When a fact needs a new file

A new file is correct when **all three** conditions are true:

1. The fact stays true for a long time: it describes how things *are*, not what happened.
   What happened goes in `CHANGELOG.md`, and what is open goes in `TODO.md`.
2. Somebody derived it again twice, or it cost more than one hour once.
3. It does not fit the scope of an existing file.

Until all three are true, put the fact in the closest existing file, usually `gotchas.md` or `core-mechanics.md`.
Most projects work for months with only the seed set.

### Files that projects often add

This is not a checklist: each row is a trigger that possibly never occurs here.
When one occurs, create the file, answer the question in the third column, and add its rows to this index and to `keywords.md`.

| Create | When | The question that it must answer |
| --- | --- | --- |
| `data-model.md` | The project owns persistent data that an agent can read wrongly. | What is one record, in which units, and what does a rebuild make out of date? |
| `parameters.md` | The settings do not fit in the table in `core-mechanics.md` any more, or a live value is different from the default in the repository. | What is this value now, and where does the code read it? |
| `interpreting-evaluation.md` | Success is a number, and that number is too optimistic in ways that the number itself cannot show. | By how much must I reduce this number, and why? |
| `performance-log.md` | People record that number again and again and compare the rows. | Does this become better or worse, and what changed it? |
| `<tool-name>.md` | One script of your own does the analysis, and it has flags that change *what it measures*. | Which command answers my question, and what does its output not include? |
| `external-apis.md` | One provider surprised people more than two times. | What does this service do that its own documentation does not say? |
| `regenerating-artifacts.md` | A committed file is build output, not source. | Which command builds it again, and what must agree with production so that the result is valid? |
| `<subsystem>.md` | The explanation of one component needs more than a paragraph, **and** the component can fail independently of the core mechanics. | Which states does it have, and what does it do that nobody would see in the code? |
| `deployment.md` | Something goes to an environment that you do not edit directly. | What is the one deploy command, and what fails without an error? |
| `invalidation-plan.md` | Somebody checked the whole project again by hand at least once. | After this change, what must run again, and what proves that it passed? |
| `proposal-<slug>.md` | A change of direction in §E of `TODO.md` needs more than one paragraph. | What does it propose, what does it cost, and what must the owner decide? Its first line is `**Status:** not agreed`. When the owner agrees, its work goes to `TODO.md`; when the owner rejects it, it goes to `rejected-ideas.md`. Then delete it. |
| `project-outcomes.md` | The project stops, or it pauses for a long time. | What did the project find, with each result in one table? What still runs, how do I stop it, and which command must nobody run? What was deleted, how do I make it again, and what would open the project again? |
| `experiments/<YYYY-MM>-<slug>.md` | You are about to run something, and you want a specific result. | What did I predict, and what will I do with each possible result? |

The last row is the most important: if you write the decision rule after you see the result, the rule always agrees with that result.

### Rules that every file here follows

- **A `*keywords:*` line** directly under the title, with the symbols that somebody would search for with grep.
  `CHANGELOG.md` uses the same rule, so one search covers both.
- **Only the present tense.**
  Dates and history belong in `CHANGELOG.md`.
- **Each rule has its incident**, in a `*Because:*` clause.
- **Short text.**
  One precise sentence is better than three long ones.
  Give the reason for a rule only where the reason changes what somebody does.
  Remove repeated statements, second examples and closing statements.
  When a file grows, look first for text to delete, and only then for text to add.
- **One sentence per line**, and the other Markdown rules in [`dos-and-donts.md`](dos-and-donts.md).
- **Rows in this index and in `keywords.md`**, added in the same commit as the file.

### When to split a file

Split a file when two of its sections answer questions that different people ask at different times.
Length alone is a weak sign; two different groups of readers is a strong sign.
After approximately 150 lines, look for the place to split, or for text that is not necessary.

### When to delete a file

If a file stays empty, or nobody opens it, for one month, delete it and its two index rows.
Git keeps the history, and the conditions above tell you if the project needs the file again.
