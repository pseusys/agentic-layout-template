# Rejected ideas — do not propose them again without new evidence

*keywords:* rejected, tried, did not work, negative result, reopen, settled, review, try again

This file records the decisions NOT to do something, so that nobody finds them again and argues about them again from the start.
The open questions are in [`../TODO.md`](../TODO.md); this file is for the questions that are settled.

Each entry says what was proposed, what was measured, and what new evidence is necessary to open the question again.
"Rejected" here means *tried, and the result was not worth it*, or *rejected by the owner for design reasons*; it does not mean "never tried".
Each entry has the date of its decision, so that somebody can see the age of its evidence.
When the work in §A of [`../TODO.md`](../TODO.md) is done, an item reviews each entry again, and it tries each idea again whose reason is gone.

<!--
  FOR WORK WITH AGENTS, THIS FILE GIVES THE MOST VALUE IN THE KNOWLEDGE BASE.
  Every good agent proposes the same short list of likely improvements.
  Without this file, each rejection again costs a full investigation; with it, it costs one search.

  IT IS ALSO THE MOST DIFFICULT FILE TO MAINTAIN, because a record of something that did not work feels like a record of a failure.
  It is not a failure.
  A negative result that has a good record saves time forever.

  START WITH AN EMPTY FILE.
  The first entry comes the first time that somebody tries something and stops it, usually in the first month.
-->

<!--
  ============================ ENTRY TEMPLATE ============================

  ## <The idea, written as what it proposed to do> (<YYYY-MM-DD>)

  *keywords: <symbols, config keys, item ids, the terms that somebody would use to propose this again>*

  **Idea.**
  What was proposed and the reasons for it, in its STRONGEST form.
  If the record makes the idea look weak, somebody proposes it again, because the better version of the next person looks new.

  **What was tried.**
  The test, the scope, both groups, and the result with its uncertainty.
  Include the cases where it LOOKED good.

  **Why rejected.**
  One of these:
    - it did not work outside the case that it was developed on (give both results)
    - it worked, but its cost was too high (say who decided, and for which reasons)
    - the current tools cannot evaluate it (say which tools are necessary)

  **What would reopen it.**
  The specific new evidence that justifies a new look: a sample size, a tool capability, or an assumption that changed.
  Without this, people read the entries here as permanent bans, and good ideas stay rejected after their reason is gone.

  ========================================================================

  TWO TYPES OF ENTRY, AND BOTH ARE NECESSARY:

  1. TRIED, AND THE RESULT WAS NOT WORTH IT.
     Also record the good early result.
     The next proposal will find exactly the number that looked good during development, and it will be enthusiastic about it.

  2. REJECTED FOR DESIGN REASONS.
     Nobody disagreed with the measurement; the owner did not accept the cost.
     Say so clearly, so that nobody runs the numbers again to change a decision that numbers cannot change.
     A decision about values is a correct reason for a rejection, and the entry must call it a decision about values, not a measurement.
-->

## Ban the semicolon in the prose (2026-10-22)

*keywords:* semicolon, STE 8.1, check_ste.py, ste-lint.py, ste_lint.py, STE006

**Idea.**
ASD-STE100 rule 8.1 forbids the semicolon, and each STE linter that we examined checks it.
The check is mechanical and gives no false findings.

**What was tried.**
The linters of `danyuchn/asd-ste100-skill` and `DotDebian/asd-ste100-skill` ran on the Markdown files of this repository.
Both found the same 53 semicolons, all in prose, in 11 files.

**Why rejected.**
A design decision of the owner, not a measurement.
The semicolon stays permitted here, as a deviation from STE.

**What would reopen it.**
A decision of the owner to follow STE section 8 completely.

## Replace "so" and "so that" (2026-10-23)

*keywords:* so, so that, thus, STE 1.1, REPLACED_WORDS, check_ste.py

**Idea.**
The STE dictionary does not approve "so" or "so that".
It approves "thus" for the meaning "for that reason".

**What was tried.**
On 2026-10-23, 40 lines of this repository had "so that", and 72 other lines had "so".

**Why rejected.**
A design decision of the owner: "so" and "so that" stay permitted.
STE gives no single replacement, so each use needs a rewrite by hand.

**What would reopen it.**
A decision of the owner to follow the STE dictionary for conjunctions.

## Warn about the passive voice (2026-10-22)

*keywords:* passive voice, STE 3.6, check_ste.py, passive-voice, STE002

**Idea.**
ASD-STE100 rule 3.6 asks for the active voice.
A regular expression finds most passive verbs: a form of "be" and a past participle.

**What was tried.**
The same two linters found 63 and 71 passive verbs in the Markdown files of this repository.
Some of these sentences are correct STE, because rule 3.6 permits the passive voice in a description when the agent is unknown.

**Why rejected.**
A design decision of the owner: the passive voice stays in the text, and `check_ste.py` does not report it.

**What would reopen it.**
A decision of the owner to remove the passive voice from the text.

## A rule to keep each hedge in a rewrite (2026-10-22)

*keywords:* hedge, modality, may, can, keep the hedge, danyuchn

**Idea.**
A rewrite into STE must not change the confidence of a claim, for example "can fail" into "fails".
`danyuchn/asd-ste100-skill` has this rule, and it supports the evidence rules in [`dos-and-donts.md`](dos-and-donts.md).

**What was tried.**
Nothing: a script cannot check this rule.

**Why rejected.**
A design decision of the owner, possibly not final.

**What would reopen it.**
A review that finds a rewrite into STE that changed a claim.

## Check each word against the STE dictionary (2026-10-22)

*keywords:* dictionary, approved words, STE 1.1, word list, unknown word, memelint, 0xpili

**Idea.**
ASD-STE100 permits only the approved words of its dictionary, in their approved meanings.
A script can compare each word with a list of the approved words.

**What was tried.**
No run here.
`0xpili/simplified-technical-english` ships the 869 approved words of Issue 7, and `memelint` makes its list from the PDF of the user.
The tools page of the STEMG says that a word checker gives "unknown word" alerts until you add the glossary of the project.

**Why rejected.**
ASD owns the dictionary, so this repository cannot ship it.
In software docs, most words are technical names, so the glossary of each project becomes long before the check is useful.

**What would reopen it.**
A dictionary with a free licence, and a project that agrees to keep a glossary of its technical names.

## Find synonyms automatically (2026-10-22)

*keywords:* synonym rotation, terminology drift, STE 1.11, STE 9.4, SYNONYM_GROUPS, STE019, REPLACED_WORDS

**Idea.**
STE rule 1.11 asks for one word for one meaning.
A script can report a file that uses two words of one synonym group, for example "check" and "verify".

**What was tried.**
The danyuchn linter found 21 such pairs in the Markdown files of this repository, and the DotDebian linter found 9.
Most pairs are words with different meanings here, for example "check" and "confirm".

**Why rejected.**
Most findings are false.
The explicit list `REPLACED_WORDS` in `check_ste.py` does the same work without false findings.

**What would reopen it.**
A synonym list that gives fewer false findings than true findings on this repository.

## Check the 20-word limit of an instruction (2026-10-22)

*keywords:* instruction, procedure, 20 words, STE 5.1, MAX_WORDS, --max-words, procedural mode

**Idea.**
STE rule 5.1 permits 20 words in an instruction, and [`dos-and-donts.md`](dos-and-donts.md) states this limit.
`check_ste.py` checks only the limit of 25 words, for a description.

**What was tried.**
The `auto` mode of the DotDebian linter guesses which sentences are instructions.
It found 6 instructions with more than 20 words in this repository.
Of these 6, 2 were instructions with 21 words, and 4 were descriptions or joined lines.

**Why rejected.**
The current tools cannot evaluate it: without a part-of-speech tagger, a script cannot tell an instruction from a description.
The guess gave more false findings than true findings.

**What would reopen it.**
A marker for instructions in the text, or a tagger without dependencies, that gives fewer false findings than true findings.

## Use an external STE linter in place of check_ste.py (2026-10-22)

*keywords:* ste_lint.py, ste-lint.py, stelint, vale, vale-llm-slop, memelint, spaCy, check_ste.py

**Idea.**
External linters check more STE rules than `check_ste.py`, for example semicolons, the passive voice and the paragraph length.
The linter of `DotDebian/asd-ste100-skill` has no dependencies, and its licence is MIT.

**What was tried.**
The DotDebian and danyuchn linters ran on the Markdown files of this repository.
The DotDebian linter found 43 sentences with too many words, and `check_ste.py` found 0.
In the lines that we checked, both external linters joined a bold lead sentence or a comment block to the next line.

**Why rejected.**
On the layout of this repository, with one sentence on each line, the external sentence split gives false findings.
The external linters also do not read the comments of Python, TOML and YAML files.
`stelint`, `vale-llm-slop` and `memelint` need spaCy, Vale or a separate binary, and the scripts here have no dependencies.

**What would reopen it.**
An external linter that reads the same file types and gives no false sentence-length findings on this repository.

## Lint TypeScript with ESLint and format it with Prettier (2026-11-23)

*keywords:* eslint, typescript-eslint, prettier, eslint-config-prettier, biome, typescript, javascript

**Idea.**
Prettier formats TypeScript with the house width of 1000.
It can also quote all the property names of an object when one name needs quotes (`quoteProps: consistent`).
ESLint with `typescript-eslint` has many rules that use the types of the compiler, for example `no-floating-promises` and the `no-unsafe-*` rules.
It also checks two house rules that Biome cannot check: no `TODO` comments (`no-warning-comments`), and no dynamic `import()`.

**What was tried.**
On 2026-11-23, the two options were compared with the documentation of Biome 2.6.8.
The Biome config in `coding-guidelines.md` was tested on sample files.
ESLint cannot replace Prettier, because ESLint has no formatter: its formatting rules are deprecated.
Thus this option needs two tools for one language.
Biome alone formats and lints TypeScript, JavaScript and CSS, but its maximum width is 320, and it has no `quoteProps: consistent`.

**Why rejected.**
A design decision of the owner: one tool for each language, where one tool can do the work.
The width of 320 and the smaller number of rules that use types are the accepted cost.

**What would reopen it.**
A bug that only a rule of `typescript-eslint` finds, and that occurs in this project more than once.
