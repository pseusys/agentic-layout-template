# QUICKSTART — adapting this template to a concrete project

This directory is a documentation layout for repos worked on with AI coding assistants.
It is not a project.
Everything in it is either structure to keep, or an HTML-comment placeholder describing what to write in its place.

**Read this file end to end before editing anything.**
It is written for the agent doing the adaptation, with the user present to answer questions.

---

## What the layout is

Four documents and a knowledge base, each with one job.
The split is the point: when a fact has exactly one correct home, it gets written down instead of re-derived, and it gets found instead of re-discovered.

| File | Its one job | Rots if… |
| --- | --- | --- |
| `README.md` | what this is, for a human arriving cold | it oversells the numbers |
| `AGENTS.md` | orientation, routing and working rules, for an agent arriving cold | it accumulates depth instead of pointers |
| `TODO.md` | open work only, tiered by *when it can happen* | finished items stay |
| `CHANGELOG.md` | what changed, and the evidence | it turns into a release log |
| `memory/` | how things work *now*, and what was decided | it fills up with files nobody opens |

Five principles hold it together.
They are what you are actually transplanting:

1. **Every rule carries the incident that produced it.**
   A rule with no cost attached gets rationalized away by the next agent under time pressure.
2. **Negative results are recorded as carefully as positive ones.**
   Capable agents propose the same plausible ideas repeatedly, and `memory/rejected-ideas.md` is what makes each rejection cost one grep instead of one investigation.
3. **Documentation is updated in the same step as the change**, never later.
4. **The knowledge base is grown, never pre-filled.**
   `memory/` ships with the files every project earns and nothing else.
   There are no template files waiting to be filled in: a stub is read once by every new agent and teaches that the index is padding, which is what makes the useful entries get skipped too.
5. **A chore done twice becomes a script, and every rule has a linter behind it.**
   `memory/scripts/` holds the scripts, `verify_memory.py` checks that everything above is still true, and `ruff.toml` beside it lints the scripts themselves.
   `.github/workflows/lint.yaml` runs both on every push, so the rules hold on machines other than the one that wrote them.
   A guideline that cannot catch its own author is not being enforced.

There is also a **development routine** in `AGENTS.md` — plan, confirm, tests first, implement, work out what was invalidated, re-run the cheap part and file the rest, test, lint, report.
It is the sequence the rest of the layout is built to support.

---

## Phase 1 — harvest before you ask

**Do not ask the user anything you can find out yourself.**
An interview that opens with questions answerable by `ls` wastes the user's attention on the cheap questions and spends none of it on the expensive ones.

Read the repo first and draft answers to as much as you can:

- entrypoints, package layout, where the tests live, how they are invoked
- the build, run and deploy commands, from CI config, scripts, Makefile, README
- config files, and which look generated rather than hand-written
- `git log` — what has been worked on recently, and at what cadence
- the last thirty commit messages, for recurring pain: revert, fix, hotfix
- existing docs anywhere in the tree, including stale ones

Write the draft answers into the placeholders you can already fill.
Then take the *gaps* to the user.

---

## Phase 2 — interview

Ask in **batches of related questions**, not one at a time, and lead each with your own draft answer so the user is correcting rather than composing.
Use a structured choice where the answer is one of a few options; ask in prose where the answer is a paragraph.

Stop and ask immediately if an answer would change what you write.
Continue without asking when a sensible default exists — state the assumption in the file and move on.

### Batch 1 — identity and scope *(blocking; ask first)*

1. What is this project, in one sentence a stranger would understand?
2. What are the pipeline's stages, in order?
3. Who reads the agent's reports — one maintainer, a team, a client?
4. Is there a production deployment, and if so, how does code reach it?
5. Is there a quantitative success criterion, or is success qualitative?

*Question 5 decides the shape of the whole knowledge base.*
If success is quantitative, several documents become due at once — evaluation caveats, a performance log, a tooling reference — and `AGENTS.md` responding rule 2b needs a headline metric.
If it is qualitative, none of them apply: delete rule 2b, keep the evidence section of `memory/dos-and-donts.md` short, and answer "how do we tell whether a change helped?" in prose instead.
Decide now, not later.

### Batch 2 — environment *(blocking; wrong answers waste every later session)*

1. Working directory, runtime version, how the environment is activated.
2. Where secrets live, and the exact command that loads them.
3. The test invocation, verbatim, and whether it runs by hand or in CI.
4. The cheapest correctness check that runs in seconds — parse, typecheck, lint.
5. Any platform trap you already know about — encoding, shell, path mangling?
6. Which languages are in this repo, and what lints each one?
   You can usually answer this yourself from phase 1; ask only about the linters, since a project often has a preference it has never written down.

### Batch 3 — the mechanism

1. What is the central decision or transformation, in one paragraph?
2. Which file is the **source of truth** for behavior, and what does *absence* from it mean — permitted, or blocked?
3. Which committed files are **generated**, and by what?
4. Are there two implementations that mirror each other and must be changed together?
5. Which config knobs are read by nothing?
   Ask directly: most projects have one or two, and nobody volunteers them.

### Batch 4 — the expensive lessons *(the highest-value questions here)*

1. What has gone wrong in this repo that you would not want repeated?
2. What has been tried and abandoned, that someone might propose again?
3. Which number here is routinely quoted more confidently than it deserves?
4. What is currently in the repo but **not** live?
5. What has never actually been validated, but is treated as settled?

These five answers populate `AGENTS.md`'s internal rules and rule list, `memory/rejected-ideas.md`, `memory/gotchas.md`, and `TODO.md`'s NOT DEPLOYED section — the parts that make this layout worth having.
They are also what tells you which of the documents in `memory/README.md`'s growth table are already earned.

If the user has no answers yet, that is a legitimate and common outcome for a young project.
**Leave the seed files empty with their instruction comments intact, and create nothing extra.**
They fill up on their own, and an answer invented here to avoid an empty section is the one that gets quoted.

### Batch 5 — cadence *(ask last, and only where it applies)*

1. Is there an expensive, infrequent event that work gets batched behind?
   It names `TODO.md` §B.
2. What is the headline metric, and what must it never be replaced by?
3. What may an agent do here without asking, and what always needs you?
4. What counts as a release here — a tag, a deploy, a milestone?
   It sets the `CHANGELOG.md` rotation boundary.

---

## Phase 3 — fill in, in this order

Dependency order, because each step's output is the next step's input.
This is the whole of the adaptation:

1. **`AGENTS.md`** — "What this is", repo layout, the rule list, the internal rules.
   Everything else references it.
2. **`memory/gotchas.md`** — the environment traps from batch 2, as one-liners.
   Cheapest section in the layout, and immediately useful.
3. **`memory/commands.md`** — every routine invocation, with the prelude first.
   Run each one as you write it.
4. **`memory/core-mechanics.md`** — the mechanism, the source of truth, the components.
   Tunables go in its table at the bottom until there are too many to fit.
5. **`memory/coding-guidelines.md`** — delete the sections for languages this project does not use, add one for any it does that is missing, and fill the linter table.
   Every surviving row's command also goes into `memory/commands.md`, and its `Status` says whether CI actually runs it today.
6. **`memory/dos-and-donts.md`** — house rules.
   The code and documentation sections are largely ready as written; the evidence section needs this project's answers, and most of it gets deleted if success here is qualitative.
7. **`README.md`** — write it last, because it is a summary and you now have something to summarize.
8. **`memory/README.md`** and **`memory/keywords.md`** — make both indexes match the files that actually exist.
9. **`TODO.md`** — seed §A with real open work, and the NOT DEPLOYED section with the answer to batch 4 question 4.
10. **`CHANGELOG.md`** — one entry: the adaptation itself, in the entry format.
   It demonstrates the format for every future entry.

**`memory/rejected-ideas.md` stays empty.**
The first rejection usually arrives within a month, and writing one speculatively produces plausible content that does not survive contact with the first real run.

### The rule that matters most while filling in

**Never invent an incident, a number, or a rule.**
The layout's whole value is that every "because" clause is real.
A fabricated one is worse than an empty section: it will be quoted, acted on, and eventually discovered to be fiction, which discredits the true entries beside it.

If you do not know, do one of three things — ask, mark it explicitly as unverified, or leave the placeholder in place.
All three are fine.
Guessing is not.

---

## Phase 4 — create what is already earned, prune the rest

The knowledge base does not start full and get pruned; it starts small and grows.
Most of that growth happens later, during real work.
But the harvest and the interview will usually have earned a document or two already, and this is where you create those, and only those.

Read the growth table in [`memory/README.md`](memory/README.md) and check it against what the user actually told you.
Create only the documents whose trigger has **already** fired — a schema an agent could misread, a provider that has already surprised someone, a committed file that is really build output.
Each one costs three edits in the same commit: the file, a row in `memory/README.md`, and a row in `memory/keywords.md`.

Creating a document whose trigger has not fired is the mistake this phase exists to prevent.
A filled-in-looking file gets trusted, unlike an absent one.

The same holds for tooling: **a linter config is committed alongside the first file it lints, never in advance**, and so is the CI job that runs it.
A config with nothing under it has never run, cannot fail, and looks like infrastructure rather than a draft, so nobody deletes it and nobody checks it.
Write the language's rules in `memory/coding-guidelines.md` now if you like — a guideline is read as advice — but leave the enforcement until there is something to enforce.

Then prune what the four core documents assume and this project does not have:

| Delete | When |
| --- | --- |
| `TODO.md` NOT DEPLOYED section | the repo *is* the deployment |
| a `TODO.md` tier | it is empty by construction, not merely empty today |
| `README.md` Deployment section | nothing is deployed |
| `AGENTS.md` responding rule 2b | there is no single headline metric |
| `memory/core-mechanics.md` "Source of truth" section | there is one config file with obvious semantics |
| the evidence rules in `memory/dos-and-donts.md` | success here is qualitative |
| a language section in `memory/coding-guidelines.md` | nobody writes that language here |
| the performance sub-section of its Rust rules | allocation and copying are not what this project is about |

Deleting a file means deleting its row in `memory/README.md`, in `memory/keywords.md`, and in `AGENTS.md`'s routing table.
A link to a missing file is the fastest way to teach an agent that the index cannot be trusted.

---

## Phase 5 — verify

Run the script first, because it covers most of this list mechanically:

```bash
python memory/scripts/verify_memory.py --strict
ruff check --config memory/scripts/ruff.toml memory/scripts/
ruff format --check --config memory/scripts/ruff.toml memory/scripts/
```

These are the same three commands the lint workflow runs, so a pass here is a pass in CI.

Then check by hand what the script cannot:

- Every command in `README.md` and `memory/commands.md` runs as written, from the repo root.
  Actually run them.
- No `<placeholder>` or `PLACEHOLDER` comment remains in a section you claimed to fill.
- The repo layout tree in `AGENTS.md` matches reality.
- The test invocation in `memory/commands.md` is the real one.
- Nothing you wrote states an incident, a number or a limit you did not get from the repo or from the user.
  Re-read your own "because" clauses looking for this specifically — it is the failure mode of a thorough adaptation pass.

Then report to the user: which files are filled, which are deliberately empty and why, which documents you judged not-yet-earned, and which questions are still open.

---

## Phase 6 — wire it up

- If the assistant uses `CLAUDE.md`, make it a pointer to `AGENTS.md` rather than a second copy of the same content.
  Two orientation files drift, and the stale one is always the one that gets read.
- **`.gitattributes` normalizes line endings to LF**, so a checkout is byte-identical on every platform.
  If this repository already has one, merge the `* text=auto eol=lf` line into it rather than replacing the file.
- **If Python is written anywhere outside `memory/scripts/`, keep one ruff config for all Python projects** — see *Where a linter config lives* in `memory/coding-guidelines.md`.
  Move it to their common parent directory, usually the project root (a `ruff.toml`, or a `[tool.ruff]` block in an existing `pyproject.toml`), and delete `memory/scripts/ruff.toml`: ruff reads the nearest config above each file, so one config covers the automation scripts and the project's own code.
  If the scripts need different rules, keep a `memory/scripts/ruff.toml` that contains `extend = "<path to the shared config>"` and changes only those rules, with a comment that says why.
  Then update every reference to the old path: `git grep -n "scripts/ruff.toml"` lists them, and `verify_memory.py` fails on any markdown link that you miss.
- The lint workflow in `.github/workflows/lint.yaml` already runs `verify_memory.py --strict` on every branch.
  Add a job per language as you fill in the linter table, and consider a pre-commit hook for the same commands so failures arrive before the push rather than after.
- Consider an allowlist for the read-only commands this project runs constantly, so agents do not stall on permission prompts.
- Commit the adaptation as one commit, separate from any code change.

---

## Phase 7 — audit what was already here

**Skip this phase only if the repository was empty before this layout arrived.**
Everything written before it was written without these rules, so it disagrees with them until someone has checked.

Audit the existing content against the rules you just filled in: [`memory/coding-guidelines.md`](memory/coding-guidelines.md) per language, and the workflow and documentation rules in [`memory/dos-and-donts.md`](memory/dos-and-donts.md).
Ask the user first about anything that changes what counts as a conflict — which paths are vendored, generated or frozen, and which rules they already want an exception to.
One batch of questions beforehand is cheaper than an audit that assumed wrong.

Every conflict is regulated the way [`memory/coding-guidelines.md`](memory/coding-guidelines.md) says: an exception written into the guidelines, or the code fixed.
Until it is, it is a `TODO.md` item — and this phase is normally the largest batch of items the adaptation produces.
Fix nothing here; the adaptation stays one commit, separate from any code change.

Report the audit as counts per rule rather than a list of every file, and name the conflicts you would settle with an exception.

---

## Keeping it alive

The layout only pays off if it is maintained in the same step as the work.
Six habits carry almost all of that value:

1. **Add to `TODO.md` §A the moment something is agreed**, with What / How / Why.
   An idea agreed to and not written down is an idea lost.
2. **Write the `CHANGELOG.md` entry in the same commit as the change**, with its `*keywords:*` line.
   Retract in place and loudly when a later finding overturns an earlier one, and never silently delete, because someone has already quoted it.
3. **Record rejections**, with what was measured and what would reopen them.
   This is the habit that decays first and costs the most when it does.
4. **Clear `TODO.md`'s NOT DEPLOYED section on every deploy**, in the deploy commit.
   A stale entry there is worse than an empty section.
5. **Rotate `CHANGELOG.md` at each release**, into `memory/changelog-archive/`.
   The procedure is in the changelog's own Rotation section.
6. **Grow `memory/` one earned file at a time**, and delete files that stay empty.
   Expect the knowledge base to stay at its seed size for months, and expect at least one file the growth table does not anticipate — most projects grow a glossary, an incident log, or a compatibility matrix that no template could have predicted.

And one rule for the files themselves.
When a `memory/` file starts containing dates and history, the history belongs in `CHANGELOG.md`.
When `CHANGELOG.md` starts explaining how something currently works, that explanation belongs in `memory/`.
The split is what keeps both readable at ten times their current size.
