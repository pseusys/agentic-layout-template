"""Tests for verify_memory.py: the style check, which checks only the rule of one sentence per line."""

from pathlib import Path

from verify_memory import ENCODING, Report, check_style

PATH = "doc.md"


def style_warnings(root: Path, text: str) -> list[str]:
    """Return the style warnings for one Markdown file with this text."""
    (root / PATH).write_text(text, encoding=ENCODING)
    report = Report()
    check_style(root, report, [])
    return report.warnings


def test_two_sentences_on_one_line(tmp_path: Path) -> None:
    """A second sentence on a line gives a warning with the column where it starts."""
    assert style_warnings(tmp_path, "One sentence. Two sentences.\n") == [f"{PATH}:1: two sentences on one line (column 13)"]


def test_abbreviation_is_not_a_sentence_end(tmp_path: Path) -> None:
    """The dot of an abbreviation does not end a sentence."""
    assert style_warnings(tmp_path, "Use a tool, e.g. Ruff.\n") == []


def test_code_block_is_skipped(tmp_path: Path) -> None:
    """The lines of a fenced code block are not prose."""
    assert style_warnings(tmp_path, "```text\nOne. Two.\n```\n") == []


def test_markdownlint_rules_are_not_checked(tmp_path: Path) -> None:
    """Underlined headings, blank lines, tabs, trailing spaces and the final newline are markdownlint rules."""
    assert style_warnings(tmp_path, "Title\n=====\n\n\n\tText.  ") == []
