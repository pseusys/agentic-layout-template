# Gotchas

*keywords:* <platform>, encoding, environment traps, import error, path

Platform and environment traps that have cost real debugging time.

<!--
  WHAT BELONGS HERE:
  one-line facts about the ENVIRONMENT that are true regardless of the project's domain.
  OS quirks, encoding defaults, shell behavior, library settings that crash on this platform, tool flags that silently do nothing.
  Third-party API and vendor-service quirks start here too, as one-liners, and move to their own `external-apis.md` once one provider has produced more than a couple of them.

  WHAT DOES NOT BELONG HERE:
  anything about the project's own logic, which is `core-mechanics.md`.

  THE TEST FOR AN ENTRY:
  it cost more than fifteen minutes once, and it will happen again to someone who has not seen it.

  KEEP EACH ENTRY TO ONE LINE.
  This file is scanned, not read, and it stops being scanned above about twenty lines.
  Put the symptom first and the fix second, because the symptom is what a reader arrives with.

  START IT EMPTY.
  Every entry should be earned, and there is nothing here to pre-populate.
-->

<!--
  PLACEHOLDER: one bullet per trap, in the shape "<symptom> — <cause and fix>".
  A file with nothing under this comment is a correct state for a young project, not an unfinished one.
-->
