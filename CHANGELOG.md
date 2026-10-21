# Changelog

This file is the history of the repository, step by step.
It records what changed, when, what was tested, the result, and the decision that came from it.
A source file contains a short pointer to this file, not its full history.
Explanations of how things work *now* are in [`memory/`](memory/README.md), not here.

The entries are sorted by file, or by date for a session that affects many files, with the **newest entry first** in each section.
The entries for earlier releases are frozen in [`memory/changelog-archive/`](memory/changelog-archive/).

<!--
  WHAT THIS FILE IS NOT: a release log.
  It has no version numbers and no "Added / Changed / Fixed" groups.
  Each entry is a small case report: what people believed, what they measured, what changed, and what they decided.
  This makes the entries worth a search with grep one year later.

  THE THREE-FILE SPLIT — keep it, because it stops all three files from growing too large:
    CHANGELOG.md              what changed, and the evidence (this file)
    memory/rejected-ideas.md  what was NOT done on purpose, and why
    memory/*.md               how things work NOW, with no history
  A fact that describes the current behavior belongs in `memory/`, not here.
  If an entry here needs an edit when the code changes, it is in the wrong file.
-->

## How to find an entry

Each entry has a `*keywords:*` line directly under its heading.
This line holds the identifiers, flags and constants that make the entry different from the other entries.
It is the fast way to find an entry:

```bash
grep -n "^\*keywords:.*<identifier>" CHANGELOG.md                        # the entries that name it
grep -rn "^\*keywords:.*<identifier>" memory/changelog-archive/          # the same, in earlier releases
grep -n "^##.* <YYYY-MM>" CHANGELOG.md                                   # all entries of one month
```

<!--
  THE KEYWORDS RULE IS THE MOST IMPORTANT PART OF THIS FILE.
  Nobody reads a changelog that nobody can search, and this changelog will grow to thousands of lines.
  These rules keep the search useful:
    - Write the keywords as the SYMBOLS that somebody would search for: function names, flags, constants, file names, config keys, error strings.
      Do not write topics.
    - Include the symbols that the entry REMOVED or RENAMED.
      When something is gone, a later search looks for exactly these names.
    - Include the internal reference IDs (TODO item, ticket, experiment name), so that people can follow an item from the queue to its result.
-->

Topic index — search for the text in the right column with grep to find the entries:

<!--
  PLACEHOLDER: the topic index.
  WHAT: one row for each theme that comes back in this project, and the exact text to search for it.
  Make the rows from the real questions of the readers.
  WHY: keywords help only if you know which word somebody used.
  This table connects a question from a person to the exact text that finds the answer.
  MAINTENANCE: add a row the second time that you must explain to somebody which word to search for.
-->

| Looking for | Grep |
| --- | --- |
| <!-- the question that a reader has --> | <!-- the exact identifiers to search for --> |

Decisions *not* to do something are in [`memory/rejected-ideas.md`](memory/rejected-ideas.md).
The open work is in [`TODO.md`](TODO.md).

## Rotation

This file covers **only the current release**.

At each release, in the release commit:

1. Move the entries of this file to `memory/changelog-archive/CHANGELOG-v<X>.md`, where `<X>` is the version that you close.
2. Copy the header of this file to the top of the archive file, so that people can also search it alone.
   The header is the section "How to find an entry", the keywords rule and the topic index.
3. Leave `CHANGELOG.md` with the header and no entries.
4. Record the rotation as the first entry of the new cycle, with the version and the date.

<!--
  WHY ROTATE AT ALL:
  the entry format here is long on purpose, so this file grows without a limit.
  At some point it costs more to load than it gives.
  A release is the only boundary that has a meaning for a reader.
  People ask "which version had that", and they do not ask "which quarter had that".

  WHY ARCHIVE AND NOT DELETE:
  when a search of this file finds nothing, a `grep -rn` on `memory/changelog-archive/` finds the archive file.
  If somebody deletes a retracted claim and does not archive it, the retraction does not reach the people who already quoted the claim.

  IF THIS PROJECT HAS NO RELEASES, rotate at the boundary that it has (a milestone, a deployment, a term).
  Say so here, and replace the word "release" everywhere.
  Do not rotate only because of the size: a random cut makes both parts more difficult to search than one long file.
-->

---

<!--
  ============================ ENTRY TEMPLATE ============================
  Copy the block below for each new entry.
  The newest entry comes first, at the top of the file or of its file section.

  ## <What changed, as a claim> (<YYYY-MM-DD>)

  *keywords: <symbols, flags, filenames, config keys, removed names, item ids>*

  **<The main finding, in bold, as a sentence with a verb.>**
  Then the evidence for it: what was measured, on which sample, with which method, and the number with its uncertainty.

  **What changed in the code.**
  The files and the mechanism, in short.
  Give enough detail so that somebody can find it without a diff.

  **What it means, and what was decided.**
  The result.
  If an earlier claim in this file is now wrong, say so clearly and mark it as retracted.

  ========================================================================

  RULES THAT MAKE ENTRIES USEFUL LATER:

  1. START WITH THE FINDING, not with the history.
     "X does not overshoot" is better than "Investigated whether X overshoots".
  2. GIVE THE SAMPLE SIZE AND THE METHOD.
     Without them, nobody can judge the number again later, and somebody will need to.
  3. RETRACT IN PLACE, AND CLEARLY.
     When a later entry shows that an earlier one is wrong, write "the earlier claim is withdrawn" and give the reason.
     Do not delete the old entry without a note: somebody already quoted it, and only the retraction can reach them.
  4. RECORD THE NEGATIVE RESULTS.
     An entry that says "measured, no effect" stops people from doing the same work again.
     Also copy it to `memory/rejected-ideas.md` when it settles a proposal for good.
  5. RECORD WHAT THE INVESTIGATION SHOWED, also when you did not look for it.
     A side finding from a retraction is often worth more than the claim that started the investigation.
  6. ONE ENTRY FOR EACH FINDING.
     A session with four findings gets four entries, or one dated session entry with four parts that have clear headings.
     Not one long story.
-->

<!-- PLACEHOLDER: the first entry goes here. -->
