# Changelog

Step-by-step history of this repo: what changed, when, what was tested, what the result was, and the decision that came out of it.
Source files carry a short pointer here instead of the full history inline.
Explanations of how things *currently* work live in [`memory/`](memory/README.md), not here.

Organized by file, or by date for cross-cutting sessions, **newest first** within each section.
Entries for past releases are frozen in [`memory/changelog-archive/`](memory/changelog-archive/).

<!--
  WHAT THIS FILE IS NOT: a release log.
  There are no version numbers here and no "Added / Changed / Fixed" buckets.
  Each entry is a small case report — what was believed, what was measured, what it changed, and what was decided.
  That is what makes it worth grepping a year later.

  THE THREE-FILE SPLIT — keep it, it is what stops all three from bloating:
    CHANGELOG.md              what changed and the evidence (this file)
    memory/rejected-ideas.md  what was deliberately NOT done, and why
    memory/*.md               how things work NOW, with no history
  A fact that describes current behavior belongs in `memory/`, not here.
  An entry here that has to be edited when the code changes is in the wrong file.
-->

## How to navigate this file

Every entry carries a `*keywords:*` line right under its heading, holding the identifiers, flags and constants that distinguish that entry from the rest of the file.
That is the fast path:

```bash
grep -n "^\*keywords:.*<identifier>" CHANGELOG.md                        # entries touching it
grep -rn "^\*keywords:.*<identifier>" memory/changelog-archive/          # and in past releases
grep -n "^##.* <YYYY-MM>" CHANGELOG.md                                   # everything from a month
```

<!--
  THE KEYWORDS CONVENTION IS THE POINT OF THIS FILE.
  A changelog nobody can search is a changelog nobody reads, and this one will reach thousands of lines.
  Rules that keep it working:
    - Write keywords as the SYMBOLS someone would grep: function names, flags, constants, filenames, config keys, error strings.
      Not topics.
    - Include the symbols the entry REMOVED or RENAMED.
      That is exactly what a future search is looking for when something has vanished.
    - Include the internal reference ids — TODO item, ticket, experiment name — so an item can be traced from queue to outcome.
-->

Topic index — grep the phrase in the right column to land on the entries:

<!--
  PLACEHOLDER: the topic index.
  WHAT: one row per recurring theme in this project, and the literal string to grep for it.
  Build it from what people actually come looking for.
  WHY: keywords only help if you know which word was used.
  This table maps a human question to the literal string that finds it.
  MAINTENANCE: add a row the second time you have to explain to someone which word to search for.
-->

| Looking for | Grep |
| --- | --- |
| <!-- the question a reader arrives with --> | <!-- the literal identifier(s) to grep --> |

Decisions to *not* do something are in [`memory/rejected-ideas.md`](memory/rejected-ideas.md).
Open work is in [`TODO.md`](TODO.md).

## Rotation

This file covers the **current release only**.

On each release, in the release commit:

1. Move this file's entries to `memory/changelog-archive/CHANGELOG-v<X>.md`, where `<X>` is the version being closed.
2. Copy this header — the navigation section, the keywords convention, and the topic index — to the top of the archived file, so it stays searchable on its own.
3. Leave `CHANGELOG.md` with the header and no entries.
4. Note the rotation as the first entry of the new cycle, with the version and the date.

<!--
  WHY ROTATE AT ALL:
  the entry format here is deliberately verbose, so this file grows without bound and eventually costs more to load than it returns.
  Rotating at a release is the only boundary that is meaningful to a reader — "which version was that in" is a question people actually ask, unlike "which quarter was that in".

  WHY ARCHIVE RATHER THAN DELETE:
  the archived file is what a `grep -rn` over `memory/changelog-archive/` finds when a search of this file turns up nothing.
  A retracted claim that is deleted rather than archived reaches nobody who already quoted it.

  IF THIS PROJECT HAS NO RELEASES, rotate on whatever boundary it does have — a milestone, a deployment, a term — and say so here, replacing "release" throughout.
  Do not rotate on size alone; an arbitrary cut point makes both halves harder to search than one long file.
-->

---

<!--
  ============================ ENTRY TEMPLATE ============================
  Copy the block below for each new entry.
  Newest first, at the top of the file or of its file-specific section.

  ## <What changed, as a claim> (<YYYY-MM-DD>)

  *keywords: <symbols, flags, filenames, config keys, removed names, item ids>*

  **<The headline finding, in bold, as a sentence with a verb.>**
  Then the evidence that supports it: what was measured, on what sample, with what method, and the number with its uncertainty.

  **What changed in the code.**
  The files and the mechanism, briefly.
  Enough that someone can find it without a diff.

  **What it means, and what was decided.**
  The consequence.
  If a previous claim in this file is now wrong, say so explicitly and mark it retracted.

  ========================================================================

  RULES THAT MAKE ENTRIES USEFUL LATER:

  1. LEAD WITH THE FINDING, not the chronology.
     "X does not overshoot" beats "Investigated whether X overshoots".
  2. CARRY THE SAMPLE SIZE AND THE METHOD.
     A number without them cannot be re-judged later, and it will be re-judged.
  3. RETRACT IN PLACE, LOUDLY.
     When a later entry overturns an earlier one, say "the earlier claim is withdrawn" and give the reason.
     Do not silently delete the old entry: someone has already quoted it, and the retraction is the only thing that reaches them.
  4. RECORD THE NEGATIVE RESULTS.
     An entry saying "measured, no effect" is what stops the same work being redone.
     Cross-file it into `memory/rejected-ideas.md` when it settles a proposal for good.
  5. RECORD WHAT THE INVESTIGATION SURFACED, even when it is not what you were looking for.
     Incidental findings from a retraction are routinely worth more than the claim that prompted it.
  6. ONE ENTRY PER FINDING.
     A session that produced four findings gets four entries, or one dated session entry with four clearly-headed parts.
     Not one narrative.
-->

<!-- PLACEHOLDER: the first entry goes here. -->
