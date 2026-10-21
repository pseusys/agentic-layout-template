# DOs and DON'Ts

*keywords:* coding standards, conventions, workflow, markdown, linting, evidence, pre-registration

<!-- PLACEHOLDER: extend the keywords line above with this project's own terms. -->

House rules for working in this repo.
Most exist because breaking them has already cost something here.

<!--
  HOW TO USE THIS FILE:
  the entries in "Code", "Documentation" and "Working with the user" are near-universal and can stay as written.
  They are general standards for agent-assisted work, not facts about any particular project.
  The "Evidence" and "Changing production behavior" sections are mostly project-specific and are placeholdered.
  Every rule you ADD should carry the reason it exists.
  A rule with no cost attached is one the next agent will rationalize away.
-->

---

## Code

These are the workflow rules — what to change and when.
How the code itself is written, per language, is in [`coding-guidelines.md`](coding-guidelines.md), along with the linter that enforces each set.

**DO prefer editing over adding.**
Extend an existing function rather than creating a new one, unless the abstraction is used in at least two places.

**DO delete code eagerly.**
Whenever a piece of code becomes obsolete, legacy, no longer used: it should be deleted.
Note, that deleting it does not mean removing it forever: the code will stay in git history and can be restored any time.

**DON'T abstract prematurely.**
Three similar lines beat a helper used once.

**DON'T add defensive padding.**
No error handling for scenarios that cannot happen.

**DON'T add comments to code you didn't touch.**
Add one only where the logic is genuinely non-obvious.

**DON'T leave backward-compatibility shims.**
Remove deleted code completely — no `# removed` markers, no re-exports, no `_old_` aliases.

**DO keep long narrative out of code.**
A docstring says what the thing does and points at `memory/` for why.
When you find yourself writing the third paragraph, it belongs in a doc file.

<!--
  PLACEHOLDER: the duplicated-constant policy.
  WHAT: name the module that is the single source of truth for this project's core constants, and the rule that nothing may re-declare them.
  WHY: state it with the count of places the constant had drifted to before it was centralized.
  A rule with a number attached survives; a rule without one does not.
-->

<!--
  PLACEHOLDER: parallel implementations that must be kept in sync.
  WHAT: any two pieces of code that mirror each other — a simulator and the production path, a client and a server validator, a fast path and a reference path.
  Name both, and the rule: change one, change the other in the SAME commit.
  WHY: these diverge silently, and the divergence is only discovered as a mysterious discrepancy months later.
  DELETE if the project has no such pair, but check first, because most do.
-->

**DO run the cheap check after editing**, and the full suite before committing.
Both are in [`commands.md`](commands.md), along with the linter for each language.

**DO follow the development routine in [`../AGENTS.md`](../AGENTS.md)** for anything feature-sized: plan, confirm, tests first, implement, work out what was invalidated, re-run the cheap part and file the rest, test, lint, report.

After every change, scan imports, function parameters and comments for staleness, and grep for symbols you deleted.

---

## Documentation

The docs are load-bearing, so they get linted like code.

**DO write one sentence per line.**
No hard wrapping at a column.
A changed sentence then produces a one-line diff instead of a reflowed paragraph.

**DO keep it short.**
One precise sentence beats three thorough ones.
Give a rule its reason only where the reason changes what someone does, and cut restatements, second examples and closing aphorisms.
When a doc grows, look for what to delete before what to add.

**DO write in ASD-STE100 Simplified Technical English (STE).**
This applies to the docs, the code comments, the commit messages and the replies to the user.

- Use one word for one meaning, and use the simple word: "use", not "utilize"; "make sure", not "ensure".
- Write 20 words or fewer in an instruction, and 25 words or fewer in a description.
- Write one topic in a sentence, and one instruction in a sentence.
- Use the active voice, and use the imperative for an instruction.
- Do not use idioms, metaphors, slang or contractions.
- Write "for example", not "e.g.", and "that is", not "i.e.".
- Keep technical names as they are: commands, file names, rule names and options.

No linter checks STE, so the person who reviews a change checks it.

**DON'T write the same thing in two documents.**
Link to the one that owns it instead, and let the pointer carry the update when the target changes.
Two copies drift, and nothing on either of them says which is stale.

**DO keep the two indexes in sync with the files.**
Adding a `memory/` doc is three edits in one commit: the file, a row in [`README.md`](README.md), and a row in [`keywords.md`](keywords.md).
Deleting one is the same three in reverse.

**DO give every `memory/` doc a `*keywords:*` line** directly under its title, holding the symbols someone would grep.

**DO verify before committing a documentation change:**

```bash
python memory/scripts/verify_memory.py
```

It checks links, both indexes, and the markdown rules below.
Structural problems fail the run; style problems warn unless you pass `--strict`.
`--fix` reflows any one-sentence-per-line violations in place before you check.

**DON'T drop `--strict` to accommodate one legacy file.**
Exempt that path instead — `--style-exempt '<glob>'`, repeatable — which leaves every other file checked.

**DO enforce it somewhere that isn't a habit.**
A pre-commit hook (`python memory/scripts/verify_memory.py --quiet`) or one CI step keeps this true after the third week.

The full rule set is in [`../.markdownlint.jsonc`](../.markdownlint.jsonc), for editors and for `markdownlint-cli2` if this project has Node available.
It sets `default: true`, so a markdownlint upgrade can add a rule and fail a build that passed yesterday; that is intended, and the fix is to satisfy the new rule rather than to pin the old version.
`verify_memory.py` enforces the subset that matters with no dependencies at all.
The rules worth knowing without opening the config:

- ATX headings (`##`), never underlines
- table pipes padded with single spaces, delimiter rows written `| --- |`
- the `*keywords:*` label italic, the terms after it plain, so the line is not read as a heading
- fenced code blocks with backticks, always with a language tag
- dashes for bullets, two-space indent for nesting
- one blank line between blocks, never two
- no trailing whitespace, no tabs outside a `makefile` fence, newline at end of file
- no line-length limit, because sentences are the unit

---

## Evidence

**DO follow the internal rules in [`../AGENTS.md`](../AGENTS.md).**
They live there, next to the responding rules, so both are in the file every agent reads first.

**DO record rejections**, measured or on design grounds.
A tried-and-rejected idea goes in [`rejected-ideas.md`](rejected-ideas.md) with what was measured, so it is not re-argued six weeks later.

**DON'T report a change as working on the strength of the check you ran to build it.**
Name what would have failed if it were wrong, and run that.
<!--
  PLACEHOLDER: make this concrete.
  Name the specific confirmation this project's agents keep substituting for a real check — a passing build read as passing behavior, a log line read as a completed write, a green unit test for a path that is only exercised end to end.
-->

<!--
  THE REST OF THIS SECTION APPLIES ONLY IF THE PROJECT MEASURES ITSELF QUANTITATIVELY.
  If success here is qualitative, stop at the three rules above and delete the rest.
  An evidence section full of statistics rules that nothing in the repo produces is read once and then ignored, along with the three rules that did apply.

  If it does measure itself, the prompts below are starting points.
  Each needs this project's own incident attached, and each pairs with a document that gets created when it is earned — see `README.md`.

  **DO write the prediction before running the test.**
    An analysis run first and interpreted afterwards will find something.
    Append the count that gives this rule force: "this project has produced N findings that looked strong at first and did not survive an independent check".

  **DO replicate on an independent slice** before acting on any per-segment result.
    Split-half is the cheap version.

  **DON'T quote a measurement without its caveats.**
    State the magnitude of the known optimism in one clause, and point at where it is quantified.

  **THE SMALL-SAMPLE RULE.**
    The sample size below which a result is not a result here, WITH THE ARITHMETIC.
    "Small sample" is ignorable; a computed false-positive rate is not.

  **DO record measured performance moves** with the control arm beside them, and the provenance that makes the row comparable to the row above it.
-->

---

## Changing production behavior

**DO consider the blast radius.**
After any change, ask which stages it affects, and re-run only those.

<!--
  PLACEHOLDER: this project's stage list, in dependency order, as a numbered list.
  WHY: the list is what makes "blast radius" a checkable question rather than a judgment call.
-->

<!--
  PLACEHOLDER: the "don't change production and measure at the same time" rule, phrased for this project's production system.
  DELETE only if nothing here runs continuously.
-->

**DO check whether a config knob has a code reader** before relying on it.
<!-- PLACEHOLDER: name the knobs in this project that are read by nothing, because setting one is a silent no-op. -->

<!--
  PLACEHOLDER: the full rebuild sequence, or a pointer to the section of `commands.md` that holds it.
  WHY: this is run rarely and misremembered every time.
  Written down it is five minutes; reconstructed it is an afternoon, and usually one missing step.
-->

---

## Working with the user

**DO chain long-running actions.**
Waiting on a permission prompt can cost hours.
Ask for the approved list to be extended when something you need is missing.

**DO write a script the second time you do a chore by hand.**
The rule and the conventions are in [`automation-scripts.md`](automation-scripts.md).

<!--
  PLACEHOLDER: what must never be committed, and why.
  WHAT: the ignored paths that hold sensitive or environment-specific data, and any data that can only be supplied manually by the owner.
  WHY: an agent that does not know a directory is sensitive will helpfully commit it.
-->
