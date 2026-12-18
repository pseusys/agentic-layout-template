# QUICKSTART — how to adapt this template to a project

This directory is a documentation layout for repositories that people work on with AI coding assistants.
It is not a project.
Each part of it is a structure to keep, or an HTML-comment placeholder that describes what to write in its place.

**Read this file to the end before you edit anything.**
It is for the agent that does the adaptation, while the user is present to answer questions.

---

## What the layout is

The layout has four documents and a knowledge base, and each one has one job.
This split is the important part.
When a fact has exactly one correct place, people write it down, and they do not derive it again.
They also find it, and they do not discover it again.

| File | Its one job | It becomes useless when… |
| --- | --- | --- |
| `README.md` | what this is, for a person who is new to the project | it makes the numbers look better than they are |
| `AGENTS.md` | orientation, routing and work rules, for an agent that is new to the project | it collects details instead of pointers |
| `TODO.md` | only the open work, in tiers by *when it can occur* | finished items stay in it |
| `CHANGELOG.md` | what changed, and the evidence | it becomes a release log |
| `memory/` | how things work *now*, and what was decided | it fills with files that nobody opens |

Five principles keep the layout together.
They are the part that you move to the new project:

1. **Each rule has the incident that caused it.**
   If a rule has no cost, the next agent ignores it when it has little time.
2. **Negative results are recorded as carefully as positive results.**
   Good agents propose the same likely ideas again and again.
   `memory/rejected-ideas.md` makes each rejection cost one search, not one investigation.
3. **The documentation is updated in the same step as the change**, never later.
4. **The knowledge base grows from real needs, and nobody fills it in advance.**
   `memory/` contains only the files that every project needs.
   There are no template files that wait for content.
   Every new agent reads a stub once, and the stub teaches it that the index contains empty files, so it also skips the useful entries.
5. **A task that you do twice becomes a script, and each rule has a linter.**
   `memory/scripts/` holds the scripts, `verify_memory.py` checks that the rules above are still true, and `ruff.toml` next to it lints the scripts.
   `.github/workflows/lint.yaml` runs both on each push, so that the rules also apply on other machines.
   If a guideline cannot catch its own author, nothing enforces it.

`AGENTS.md` also contains a **development routine**.
Its steps are: plan, confirm, tests first, implement, find what is out of date, do the fast part and queue the rest, test, lint, report.
The rest of the layout exists to support this sequence.

---

## Phase 1 — collect the facts before you ask

**Do not ask the user a question that you can answer yourself.**
If the interview starts with questions that `ls` can answer, the user spends attention on easy questions and has none left for the difficult ones.

Read the repository first, and write draft answers for as much as you can:

- the entry points, the package layout, the location of the tests, and how to run them
- the build, run and deploy commands, from the CI config, the scripts, the Makefile and the README
- the config files, and which of them look generated and not written by hand
- `git log`: what people worked on recently, and how often
- the last thirty commit messages, to find problems that come back: reverts, fixes, hotfixes
- the existing docs in the tree, also the ones that are out of date

Write the draft answers into the placeholders that you can already fill.
Then take the *gaps* to the user.

---

## Phase 2 — interview

Ask **groups of related questions**, not one question at a time.
Give your own draft answer first in each group, so that the user corrects an answer and does not write one.
Use a choice list when the answer is one of a few options, and ask in prose when the answer is a paragraph.

Stop and ask at once if an answer changes what you write.
If a sensible default exists, do not ask: write the assumption in the file and continue.

### Group 1 — identity and scope *(blocking; ask first)*

1. What is this project, in one sentence that a stranger understands?
2. What are the stages of the pipeline, in order?
3. Who reads the reports of the agent: one maintainer, a team, or a client?
4. Is there a production deployment, and if so, how does code get to it?
5. Is there a numerical success criterion, or is success qualitative?

*Question 5 decides the shape of the whole knowledge base.*
If success is numerical, several documents become necessary at the same time: the limits of the evaluation, a performance log, and a tool reference.
`AGENTS.md` reply rule 2b then also needs a main metric.
If success is qualitative, none of these apply.
Then delete rule 2b, and keep the evidence section of `memory/dos-and-donts.md` short.
Answer "how do we know if a change helped?" in prose.
Decide now, not later.

### Group 2 — environment *(blocking; wrong answers make every later session slower)*

1. The working directory, the runtime version, and how to activate the environment.
2. Where the secrets are, and the exact command that loads them.
3. The test command, exactly as written, and if it runs by hand or in CI.
4. The fastest correctness check that runs in seconds: a parse, a type check or a lint.
5. Each problem of the platform that you already know: encoding, the shell, changed paths.
6. Which languages this repository uses, and which tool lints each one.
   You can usually answer this from phase 1.
   Ask only about the linters, because a project often has a preference that nobody wrote down.

### Group 3 — the mechanism

1. What is the central decision or transformation, in one paragraph?
2. Which file is the **primary source** for the behavior, and what does it mean when an item is *not* in it: permitted or blocked?
3. Which committed files are **generated**, and by what?
4. Are there two implementations that copy each other and must change together?
5. Which config settings does no code read?
   Ask this directly: most projects have one or two, and nobody tells you about them without a question.

### Group 4 — the costly lessons *(the most valuable questions here)*

1. What went wrong in this repository that you do not want again?
2. What did somebody try and stop, that somebody can propose again?
3. Which number here do people quote with more confidence than it deserves?
4. What is in the repository now, but **not** in production?
5. What did nobody ever check, but people treat as a fact?

These five answers fill the internal rules and the rule list of `AGENTS.md`, `memory/rejected-ideas.md`, `memory/gotchas.md`, and the NOT DEPLOYED section of `TODO.md`.
These parts give the layout its value.
They also tell you which documents from the growth table in `memory/README.md` the project already needs.

A young project often has no answers yet, and that is a correct result.
**Leave the seed files empty, with their instruction comments, and create nothing else.**
They fill when real work occurs.
An answer that you invent here to fill an empty section is the answer that people will quote.

### Group 5 — rhythm *(ask last, and only where it applies)*

1. Is there a costly event that occurs rarely, and that work waits for?
   It gives the name of `TODO.md` §B.
2. What is the main metric, and what must never replace it?
3. What can an agent do here without a question, and what always needs you?
4. What is a release here: a tag, a deploy or a milestone?
   It sets the rotation boundary of `CHANGELOG.md`.

---

## Phase 3 — fill in the files, in this order

The order follows the dependencies, because each step gives the input for the next step.
This is all of the adaptation:

1. **`AGENTS.md`**: "What this is", the repository layout, the rule list and the internal rules.
   All other files refer to it.
2. **`memory/gotchas.md`**: the problems of the environment from group 2, one line each.
   This is the easiest section of the layout, and it is useful at once.
3. **`memory/commands.md`**: each routine command, with the prelude first.
   Run each command when you write it.
4. **`memory/core-mechanics.md`**: the mechanism, the primary source and the components.
   Settings go in its table at the bottom, until there are too many for the table.
5. **`memory/coding-guidelines.md`**: delete the sections for languages that this project does not use, and add a section for each missing language.
   Then fill the linter table.
   Also put the command of each remaining row in `memory/commands.md`, and set its `Status` to show if CI runs it now.
   Then suggest to the user each tool in *Optional linters* that matches the files or the risks of the project.
6. **`memory/dos-and-donts.md`**: the house rules.
   The code and documentation sections are mostly ready.
   The evidence section needs the answers of this project, and you delete most of it if success is qualitative.
7. **`README.md`**: write it last, because it is a summary, and now you have content to summarize.
8. **`memory/README.md`** and **`memory/keywords.md`**: make both indexes agree with the files that exist.
9. **`TODO.md`**: put the real open work in §A, and the answer to question 4 of group 4 in the NOT DEPLOYED section.
10. **`CHANGELOG.md`**: one entry for the adaptation itself, in the entry format.
    It shows the format for every later entry.

**`memory/rejected-ideas.md` stays empty.**
The first rejection usually comes within a month.
An entry that you write before then sounds correct, but it does not survive the first real run.

### The most important rule while you fill in the files

**Never invent an incident, a number or a rule.**
The value of the layout is that every "because" clause is real.
An invented clause is worse than an empty section.
People quote it and act on it.
When they find that it is not true, they also do not trust the true entries next to it any more.

If you do not know an answer, do one of three things: ask, mark the text clearly as not checked, or keep the placeholder.
All three are correct.
A guess is not.

---

## Phase 4 — create what the project needs now, and delete the rest

The knowledge base does not start full and then get smaller; it starts small and grows.
Most of the growth occurs later, during real work.
But the facts from phases 1 and 2 usually show that the project already needs a document or two.
Create those documents in this phase, and only those.

Read the growth table in [`memory/README.md`](memory/README.md), and compare it with what the user told you.
Create only the documents whose trigger **already** occurred.
For example: a schema that an agent can read wrongly, or a provider that already surprised somebody.
Another example is a committed file that is in fact build output.
Each document costs three edits in the same commit: the file, a row in `memory/README.md`, and a row in `memory/keywords.md`.

This phase exists to prevent one mistake: a document whose trigger did not occur yet.
People trust a file that looks complete, but they do not trust a file that is not there.

The same rule applies to tools: **commit a linter config together with the first file that it lints, never before**.
The same applies to the CI job that runs it.
A config with no files to lint never ran and cannot fail.
It looks like real infrastructure and not like a draft, so nobody deletes it and nobody checks it.
You can write the rules for a language in `memory/coding-guidelines.md` now, because people read a guideline as advice.
But wait with the enforcement until there is something to enforce.

Then delete the parts that the four core documents expect and this project does not have:

| Delete | When |
| --- | --- |
| the NOT DEPLOYED section of `TODO.md` | the repository *is* the deployment |
| a `TODO.md` tier | it is empty by its nature, not only empty today |
| the Deployment section of `README.md` | nothing is deployed |
| reply rule 2b of `AGENTS.md` | there is no single main metric |
| the "Source of truth" section of `memory/core-mechanics.md` | there is one config file, and its meaning is obvious |
| the evidence rules in `memory/dos-and-donts.md` | success here is qualitative |
| a language section in `memory/coding-guidelines.md` | nobody writes that language here |
| the performance sub-section of the Rust rules | allocation and copying are not important for this project |

When you delete a file, also delete its row in `memory/README.md`, in `memory/keywords.md`, and in the routing table of `AGENTS.md`.
A link to a missing file quickly teaches an agent that it cannot trust the index.

---

## Phase 5 — verify

Run the script first, because it checks most of this list automatically:

```bash
python memory/scripts/verify_memory.py --strict
ruff check --config memory/scripts/ruff.toml memory/scripts/
ruff format --check --config memory/scripts/ruff.toml memory/scripts/
pipx run mypy --strict memory/scripts
pipx run pytest memory/scripts
pipx run typos
npx markdownlint-cli2 "**/*.md"
npx @biomejs/biome@2.6.8 ci .
python memory/scripts/check_ste.py
```

The lint workflow runs these nine commands too, so a pass here is also a pass of these checks in CI.

Then check by hand what the script cannot check:

- Each command in `README.md` and `memory/commands.md` runs as written, from the root of the repository.
  Run them; do not only read them.
- No `<placeholder>` and no `PLACEHOLDER` comment stays in a section that you say you filled.
- The repository tree in `AGENTS.md` agrees with the real repository.
- The test command in `memory/commands.md` is the real one.
- After you run the commands of the project, `git status --short` shows no file that a tool made.
  Add each such path to `.gitignore` — see the ignore rule in `memory/dos-and-donts.md`.
- Nothing that you wrote gives an incident, a number or a limit that you did not get from the repository or from the user.
  Read your own "because" clauses again for this specific problem: it is the typical failure of a careful adaptation.

Then report to the user which files you filled, and which files are empty on purpose and why.
Also report which documents the project does not need yet in your opinion, and which questions are still open.

---

## Phase 6 — connect the tools

- If the assistant uses `CLAUDE.md`, make it a pointer to `AGENTS.md`, not a second copy of the same content.
  Two orientation files become different, and the out-of-date file is always the one that agents read.
- **`.gitattributes` sets the line endings to LF**, so that a checkout has the same bytes on every platform.
  If this repository already has one, add the `* text=auto eol=lf` line to it, and do not replace the file.
- **If Python exists anywhere outside `memory/scripts/`, keep one ruff config for all Python projects** — see *Where a linter config lives* in `memory/coding-guidelines.md`.
  Move it to their common parent directory, usually the project root, as a `ruff.toml` or as a `[tool.ruff]` block in an existing `pyproject.toml`.
  Then delete `memory/scripts/ruff.toml`: ruff reads the nearest config above each file, so one config covers the automation scripts and the code of the project.
  If the scripts need different rules, keep a `memory/scripts/ruff.toml` that contains `extend = "<path to the shared config>"` and changes only those rules, with a comment that gives the reason.
  Then update each reference to the old path: `git grep -n "scripts/ruff.toml"` lists them, and `verify_memory.py` fails on each Markdown link that you do not update.
- The lint workflow in `.github/workflows/lint.yaml` already runs `verify_memory.py --strict` on every branch.
  Add a job for each language when you fill the linter table.
  Also think about a pre-commit hook with the same commands, so that failures occur before the push and not after it.
- Think about an allowlist for the read-only commands that this project runs all the time, so that agents do not stop at permission prompts.
  Keep it in the local settings of the agent, which `.gitignore` lists, and do not commit it.
- Commit the adaptation as one commit, separate from all code changes.

---

## Phase 7 — audit the existing content

**Skip this phase only if the repository was empty before this layout came.**
Everything that people wrote before it did not follow these rules, so it disagrees with them until somebody checks it.

Compare the existing content with the rules that you wrote: [`memory/coding-guidelines.md`](memory/coding-guidelines.md) for each language, and the workflow and documentation rules in [`memory/dos-and-donts.md`](memory/dos-and-donts.md).
First, ask the user about each fact that changes what a conflict is.
For example: which paths are vendored, generated or frozen, and which rules they already want an exception for.
One group of questions before the audit costs less than an audit with wrong assumptions.

Settle each conflict as [`memory/coding-guidelines.md`](memory/coding-guidelines.md) says: write an exception into the guidelines, or fix the code.
Until then, the conflict is a `TODO.md` item, and this phase usually gives the largest group of items in the adaptation.
Do not fix anything in this phase: the adaptation stays one commit, separate from all code changes.

Report the audit as counts for each rule, not as a list of every file.
Also name the conflicts that you would settle with an exception.

---

## Maintenance

The layout gives value only if people update it in the same step as the work.
Six habits give almost all of that value:

1. **Add the item to `TODO.md` §A when something is agreed**, with What / How / Why.
   If nobody writes down an agreed idea, it is lost.
2. **Write the `CHANGELOG.md` entry in the same commit as the change**, with its `*keywords:*` line.
   When a later finding shows that an earlier one is wrong, retract the earlier one in its place and clearly.
   Never delete it without a note, because somebody already quoted it.
3. **Record each rejection**, with what was measured and what would open the question again.
   This is the first habit that people stop, and it costs the most when they stop it.
4. **Clear the NOT DEPLOYED section of `TODO.md` at each deploy**, in the deploy commit.
   An out-of-date entry there is worse than an empty section.
5. **Rotate `CHANGELOG.md` at each release**, into `memory/changelog-archive/`.
   The procedure is in the Rotation section of the changelog.
6. **Grow `memory/` by one file at a time, when the project needs it**, and delete files that stay empty.
   Expect the knowledge base to keep its seed size for months.
   Also expect at least one file that the growth table does not show.
   Most projects grow a glossary, an incident log or a compatibility matrix that no template can predict.

There is also one rule for the files themselves.
When a `memory/` file starts to contain dates and history, the history belongs in `CHANGELOG.md`.
When `CHANGELOG.md` starts to explain how something works now, that explanation belongs in `memory/`.
This split keeps both readable when they become ten times larger.
