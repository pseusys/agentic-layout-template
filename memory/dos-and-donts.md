# DO and DO NOT

*keywords:* coding standards, conventions, workflow, professional, privacy, personal details, quote, user name, absolute path, markdown, linting, evidence, pre-registration, provenance, same inputs, reproduce a number, subset, effect size, long jobs, gitignore, dockerignore, ignore, untracked, lock file, unlinted, repository-wide rewrite, diff size, temp doc, .temp.md, watch a test fail, mutation, settings of a result, no default, reported score, best checkpoint, default change, harness knob, independent split, launch, scheduler, session ends, machine is free, progress file, running queue, worktree

<!-- PLACEHOLDER: add the terms of this project to the keywords line above. -->

These are the house rules for work in this repository.
Most of them exist because a break of the rule already cost something here.

<!--
  HOW TO USE THIS FILE:
  the entries in "Code", "Documentation" and "Work with the user" apply to almost every project, and they can stay as they are.
  They are general standards for work with agents, not facts about one project.
  The "Evidence" and "Changes to production behavior" sections are mostly specific to a project, so they contain placeholders.
  Each rule that you ADD must give the reason why it exists.
  If a rule has no cost, the next agent finds a reason to ignore it.
-->

---

## Code

These are the workflow rules: what to change and when.
How to write the code itself, for each language, is in [`coding-guidelines.md`](coding-guidelines.md), with the linter that enforces each set of rules.

**DO edit before you add.**
Extend an existing function and do not create a new one, unless at least two places use the new abstraction.

**DO delete code early.**
When code becomes obsolete or unused, delete it.
A deletion is not permanent: the code stays in the git history, and you can restore it at any time.

**DO NOT make an abstraction too early.**
Three similar lines are better than a helper that one place uses.

**DO NOT add defensive code.**
Do not add error handling for cases that cannot occur.

**DO NOT add comments to code that you did not change.**
Add a comment only where the logic is not obvious.

**DO NOT leave backward-compatibility shims.**
Remove deleted code completely: no `# removed` markers, no re-exports, no `_old_` aliases.

**DO keep long explanations out of the code.**
A docstring says what the code does, and it points to `memory/` for the reason.
When you start a third paragraph, the text belongs in a doc file.

**DO make each long job stop and resume.**
A crash or a stop must not lose more than a few minutes of work.
The rules are in *Long jobs: save, stop, resume* in [`coding-guidelines.md`](coding-guidelines.md).

**DO ignore each file and directory that a tool makes.**
When a path that you did not write appears in the tree, add it to `.gitignore` in the same step.
For example: a cache, a build output, a test report, a virtualenv, a log, or a local setting of an editor or an agent.
Write a pattern that also matches the variants of the name (`.venv*/`, not `.venv/`).
Give the same paths to each tool that does not read `.gitignore`: `.dockerignore` for Docker, and `exclude` in `.taplo.toml` for taplo.
Commit such a path only for a reason, and write the reason as a comment in `.gitignore`.
For example, commit a lock file only when the project needs reproducible builds.
CI fails when the checks leave a file that git does not ignore.
*Because:* a path that is not ignored goes into the next commit of its directory and into the next `COPY . .` of an image.
Also, a linter that reads it gives findings that nobody can fix: markdownlint read `.pytest_cache/` until its config used `.gitignore`.
An ignored path is also an unlinted path, because ruff, Biome and markdownlint skip what `.gitignore` lists.
That is correct for downloaded sources, and wrong for code that the project writes: never ignore such code.

**DO prove a change to the whole repository on one file first.**
Run the search and replace, or the reformat, on one file, and read all of its diff.
Then run it on all files, and compare `git diff --shortstat` with the number of lines that the change must touch.
*Because:* one regex pass broke the indentation of 152 Python files, and a second pass changed each `forward()` to `forward`.
`git diff --shortstat` showed approximately 2,600 changed lines where approximately 300 were expected, and `git checkout` undid both passes.

<!--
  PLACEHOLDER: the rule for constants that exist in more than one place.
  WHAT: name the module that is the only source of the core constants of this project.
  Also give the rule that no other code declares them again.
  WHY: give the number of places that had different copies of the constant before it was moved to one place.
  A rule with a number stays in use; a rule without a number does not.
-->

<!--
  PLACEHOLDER: parallel implementations that must stay the same.
  WHAT: any two pieces of code that copy each other.
  For example: a simulator and the production path, a client validator and a server validator, or a fast path and a reference path.
  Name both, and the rule: when you change one, change the other in the SAME commit.
  WHY: these become different without a sign, and people find the difference only months later, as a strange result.
  DELETE this placeholder if the project has no such pair, but check first, because most projects have one.
-->

**DO run the fast check after an edit**, and the full test suite before a commit.
Both are in [`commands.md`](commands.md), with the linter for each language.

**DO follow the development routine in [`../AGENTS.md`](../AGENTS.md)** for each task that is as large as a feature.
Its steps are: plan, confirm, tests first, implement, find what is out of date, do the fast part and queue the rest, test, lint, report.

After each change, look for out-of-date imports, function parameters and comments, and search for the symbols that you deleted.

---

## Documentation

The docs are as important as the code, so the linters check them as they check the code.

**DO keep the repository professional, and about the work only.**
This applies to the docs, the code, the comments, the test data and the commit messages.

- Do not write details of the private life of a person, for example what somebody does outside the project, or why the work paused.
- Do not quote the messages of a conversation.
  Write the decision and its reason as a rule or as a fact.
- Do not write a date or a time outside `CHANGELOG.md`, `TODO.md` and `rejected-ideas.md`.
  There, a date shows the age of an entry, so that somebody can evaluate the entry again.
- Do not name the apps, the hardware or the CPU architecture of one machine, unless the task names them.
  Write the requirement, for example "a GPU with 8 GB of memory", not the machine that has it.
- Do not write a user name, a home directory or an absolute path of one machine.

*Because:* each clone and each fork copies the full history, and a detail stays in the history after a later commit deletes it.

**DO write one sentence per line.**
Do not wrap lines at a fixed column.
Then a changed sentence gives a diff of one line, not a diff of a whole paragraph.

**DO keep the text short.**
One precise sentence is better than three long ones.
Give the reason for a rule only where the reason changes what somebody does.
Remove repeated statements, second examples and closing statements.
When a doc grows, look first for text to delete, and only then for text to add.

**DO write in ASD-STE100 Simplified Technical English (STE).**
This applies to the docs, the code comments, the commit messages and the replies to the user.

- Use one word for one meaning, and use the simple word: "use", not "utilize"; "make sure", not "ensure".
- Write 20 words or fewer in an instruction, and 25 words or fewer in a description.
- Write one topic in a sentence, and one instruction in a sentence.
- Use the active voice, and use the imperative for an instruction.
- Do not use idioms, metaphors, slang, contractions or phrasal verbs: "find", not "find out"; "activate", not "turn on".
- Write "for example", not "e.g.", and "that is", not "i.e.".
- Keep technical names as they are: commands, file names, rule names and options.

The standard is ASD-STE100 Issue 9 (January 2025), free from the [STEMG](https://www.asd-ste100.org/STE_downloads.html).
This repository permits the semicolon, which STE rule 8.1 forbids.

[`scripts/check_ste.py`](scripts/check_ste.py) checks four parts of this rule: sentence length, contractions, replaced words and phrasal verbs.
It counts words as STE does: a quote is one word, and text in parentheses is one word and also a sentence of its own.
Each message gives the number of its STE rule.
The person who reviews a change checks the rest.
The STE checks that this repository does not use, and the reasons, are in [`rejected-ideas.md`](rejected-ideas.md).
In a comment, indent an example line by two more spaces, so that the script does not read it as prose.

**DO NOT write the same fact in two documents.**
Link to the document that owns the fact, so that the link stays correct when that document changes.
Two copies become different, and neither copy says which one is out of date.

**DO use a temp doc, `docs/<NAME>.temp.md`, for a concept that is not settled yet.**
For example: a table that fills as runs report, parameters that are not verified yet, or a proposal that the owner did not agree to.

- Its first lines say what it refines, give its status, and say where its content goes when it closes.
- It is never the only home of a finding: a result goes to `CHANGELOG.md` or to `memory/` when somebody knows it.
- Nothing permanent links to it, because it gets deleted.
  Only `TODO.md` and other temp docs link to it, and `CHANGELOG.md` gives its name as text; `verify_memory.py` checks this.
- The normal doc rules apply to it: one sentence per line, STE, and the linters.
- When the concept settles, move the content and delete the temp doc in one commit.
  A decision goes to `CHANGELOG.md` and to its `memory/` doc, and a rejection goes to [`rejected-ideas.md`](rejected-ideas.md).

**DO keep the two indexes in agreement with the files.**
A new `memory/` doc needs three edits in one commit: the file, a row in [`README.md`](README.md), and a row in [`keywords.md`](keywords.md).
A deleted doc needs the same three edits in reverse.

**DO give each `memory/` doc a `*keywords:*` line** directly under its title, with the symbols that somebody would search for with grep.

**DO check a documentation change before you commit it:**

```bash
python memory/scripts/verify_memory.py
```

It checks the links, both indexes, the links to temp docs, and the rule of one sentence per line.
Structural problems make the run fail; style problems only give warnings, unless you add `--strict`.
`--fix` splits lines that have more than one sentence, in place, before you check.

**DO NOT remove `--strict` because of one old file.**
Exempt that path instead with `--style-exempt '<glob>'`, which you can repeat; all other files stay checked.

**DO enforce the checks with a tool, not with a habit.**
A pre-commit hook (`python memory/scripts/verify_memory.py --quiet` and `npx markdownlint-cli2 "**/*.md"`) or one CI step keeps the rules true after the first weeks.

All other Markdown rules are in [`../.markdownlint-cli2.jsonc`](../.markdownlint-cli2.jsonc), for editors and for `markdownlint-cli2`, which CI runs.
It sets `default: true`, so a new markdownlint version can add a rule and make a build fail that passed the day before.
That is intentional: obey the new rule, and do not pin the old version.
These rules are useful to know without the config:

- ATX headings (`##`), never underlines
- table pipes with one space on each side, and delimiter rows written as `| --- |`
- the `*keywords:*` label in italics and the terms after it in plain text, so that nobody reads the line as a heading
- fenced code blocks with backticks, always with a language tag
- dashes for bullets, and an indent of two spaces for a nested item
- one blank line between blocks, never two
- no trailing whitespace, no tabs except in `makefile`, `xml` and `kotlin` code blocks, and a newline at the end of the file
- no line-length limit, because the sentence is the unit

---

## Evidence

**DO follow the internal rules in [`../AGENTS.md`](../AGENTS.md).**
They are there, next to the reply rules, so that both are in the file that every agent reads first.

**DO record rejections**, measured or for design reasons.
An idea that somebody tried and rejected goes in [`rejected-ideas.md`](rejected-ideas.md) with what was measured, so that nobody argues about it again six weeks later.

**DO NOT say that a change works because of the check that you used while you built it.**
Name the check that would fail if the change were wrong, and run that check.
<!--
  PLACEHOLDER: give a specific example.
  Name the confirmation that agents in this project often use in place of a real check.
  For example: a successful build read as correct behavior, or a log line read as a completed write.
  Another example is a green unit test for a path that only an end-to-end run uses.
-->

**DO watch each new test fail before you trust it.**
Break the code that the test guards, and run the test.
When the test fails, restore the code.
A test that you never saw fail, or that failed only on an import error, is a claim, not a check.
*Because:* three guard tests were written before their code, but they ran first after the code existed.
With its guard deleted, one of them still passed: a library error gave by accident the result that it asserted.

**DO check that two results come from the same inputs before you compare them.**
The build, the data, the config and the version of the code must agree, or the difference shows nothing.
If you cannot show that, write so next to the number.
*Because:* a data set was built again after the training, which changed the split of the data.
The validation scores went up by as much as 9.4 points, and nothing showed it.

**DO commit the code that made each number that a doc quotes, and write its command next to the number.**
Nobody can check a number that nobody can make again.
*Because:* 15 analysis scripts that were never in git were deleted together with their outputs.
Nobody can make again the numbers that the docs quote from them.

**DO read the settings of a result from the result itself**, not from the defaults of the tool that reads it.
A checkpoint, a report or an output file records the settings that made it, and the next stage uses those settings.
Give such parameters no default, so that a caller cannot use a different value without a sign.
*Because:* for five weeks, a second training stage built its targets from its own defaults, not from the settings of the weights that it loaded.
Nothing failed, and the loss looked normal.

**DO make sure that the number that a run reports and the file that it saves describe the same state.**
*Because:* a training script printed its final score before it loaded the best checkpoint again.
For its whole history, the printed number described a network that the script then discarded.

<!--
  THE REST OF THIS SECTION APPLIES ONLY IF THE PROJECT MEASURES ITSELF WITH NUMBERS.
  If success here is qualitative, keep only the rules above this comment and delete the rest.
  An evidence section can be full of statistics rules for numbers that the repository does not produce.
  Then people read it once and ignore it, also the rules that did apply.

  If the project measures itself, the prompts below are a start.
  Each one needs an incident of this project, and each one goes with a document that you create when the project needs it — see `README.md`.

  **DO write the prediction before you run the test.**
    If you run an analysis first and interpret it afterwards, you will always find something.
    Add the count that gives this rule its force.
    For example: "this project produced N findings that looked strong at first and did not survive an independent check".

  **DO repeat the test on an independent part of the data** before you act on a result for one segment.
    A split into two halves is the fast version.
    Check first that the part is independent: a `split="test"` once loaded the training file, so the two results were two samples of one data set.

  **A NUMBER THAT MOVES WITH A SETTING OF THE TEST HARNESS MEASURES THE HARNESS.**
    The batch size, the evaluation settings, the checkpoint selection and the split are settings of the harness, not of the model.
    Add the incident of this project, for example: "the AUC rose from 0.9644 at batch 1 to 0.9810 at batch 64, because the batch went into the beam axis".

  **A SUBSET CAN RANK THE CANDIDATES; IT CANNOT GIVE THE SIZE OF AN EFFECT.**
    Do not quote a size that you measured on a subset without the size on the full set next to it.
    The subset that you choose first is usually the easy part of the data, so it makes the effect look larger.
    Add the incident of this project, for example: "a gap of -4.24 points on 3 items became -1.28 points on 41 items".

  **DO NOT quote a measurement without its limits.**
    Give the size of the known optimism in one clause, and point to the place that measures it.

  **THE SMALL-SAMPLE RULE.**
    The sample size below which a result is not a result here, WITH THE CALCULATION.
    People ignore "small sample", but they do not ignore a calculated false-positive rate.

  **DO record measured changes of performance** with the control group next to them.
    Also record the source data that makes each row comparable to the row above it.
-->

---

## Changes to production behavior

**DO think about which stages a change affects.**
After each change, find the stages that it affects, and run only those stages again.

<!--
  PLACEHOLDER: the stage list of this project, in the order of the dependencies, as a numbered list.
  WHY: with this list, "which stages does it affect" is a question that you can check, not an opinion.
-->

<!--
  PLACEHOLDER: the rule "do not change production and measure at the same time", written for the production system of this project.
  DELETE it only if nothing here runs all the time.
-->

**DO search the docs for the numbers that a default gives, when you change that default.**
Each doc that quotes such a number is out of date, and nothing shows it.
*Because:* a calibrated radius changed from 0.8 m to 0.30 m, and four docs kept the numbers from before the change.
They were wrong by up to 2x, and only a disagreement between two docs showed it.

**DO check that the code reads a config setting** before you depend on that setting.
<!-- PLACEHOLDER: name the settings in this project that no code reads, because a change to one of them has no effect and gives no error. -->

<!--
  PLACEHOLDER: the full rebuild sequence, or a pointer to the section of `commands.md` that has it.
  WHY: people run it rarely and forget it each time.
  When it is written down, it takes five minutes; when somebody must find it again, it takes an afternoon, and usually one step is missing.
-->

---

## Work with the user

**DO put long actions in one chain.**
A wait for a permission prompt can cost hours.
When a command that you need is not on the approved list, ask the user to add it.

**DO write a script the second time that you do a task by hand.**
The rule and the conventions are in [`automation-scripts.md`](automation-scripts.md).

**DO start a long job outside the session of the agent.**
The job is a child of the session, so it stops when the session ends.
On some systems, this is also true for a child that started detached, because the session holds its whole process tree.
A background command of an agent can also stop after approximately 30 minutes.
Use a scheduler of the system, for example `systemd-run` or `cron` on Linux, `launchd` on macOS, or Task Scheduler on Windows.
*Because:* a run of 6.8 hours stopped with its session, three hours after its last epoch, and only an old progress file showed it.

**DO check with a script that the machine is free before you start a heavy command.**
No other job must run, and enough memory must be free.
Chain the check before the command with `&&`.
*Because:* a test run on a machine with a live training run killed the training run twice.

**DO report the state of a job from its progress file, with the time of its last line.**
A watcher that prints nothing is not evidence: a watcher that stopped is as silent as the watcher of a healthy job.
When the jobs of a project run longer than a session, write `long-running-tasks.md` — see the growth table in [`README.md`](README.md).

**DO NOT edit the code that a running job or queue reads.**
A job imports the files on disk when it starts, and the test gate of a queue reads them too.
Edit in a `git worktree`, and merge between runs.
*Because:* a queue gate failed three tests because somebody edited a file while the gate ran; the same tests passed on the finished file.

<!--
  PLACEHOLDER: what nobody must ever commit, and why.
  WHAT: the ignored paths that hold sensitive data or data of one environment.
  Also each piece of data that only the owner can supply, by hand.
  WHY: an agent that does not know that a directory is sensitive will commit it and think that it helps.
-->
