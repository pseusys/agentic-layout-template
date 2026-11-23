# Gotchas

*keywords:* <platform>, encoding, environment traps, import error, path

This file lists the problems of the platform and the environment that already cost real debug time.

<!--
  WHAT GOES HERE:
  one-line facts about the ENVIRONMENT that are true in every domain of the project.
  For example: strange behavior of the operating system, encoding defaults, and shell behavior.
  Other examples are library settings that crash on this platform, and tool flags that have no effect and give no message.
  Problems with third-party APIs and vendor services also start here, as one line each.
  They move to a separate `external-apis.md` when one provider caused more than two of them.

  WHAT DOES NOT GO HERE:
  facts about the logic of the project itself, which go in `core-mechanics.md`.

  THE TEST FOR AN ENTRY:
  it cost more than fifteen minutes once, and it will occur again to somebody who did not see it.

  KEEP EACH ENTRY TO ONE LINE.
  People scan this file and do not read it, and they stop when it is longer than approximately twenty lines.
  Put the symptom first and the fix second, because the reader comes with the symptom.

  START WITH AN EMPTY FILE.
  Each entry must come from a real incident, and there is nothing to write in advance.
-->

<!--
  PLACEHOLDER: one bullet for each problem, in the shape "<symptom> — <cause and fix>".
  For a young project, a file with nothing under this comment is correct, not unfinished.
-->
