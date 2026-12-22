"""Tests for verify_memory.py: the style check of one sentence per line, and the check of links to temp docs."""

from pathlib import Path

from verify_memory import ENCODING, Report, check_style, check_temp_links

PATH = "doc.md"
TEMP_DOC = "PLAN.temp.md"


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


def temp_link_errors(root: Path, rel: str) -> list[str]:
    """Return the errors of the temp-doc check, when the file at rel links to a temp doc."""
    (root / rel).write_text(f"[plan]({TEMP_DOC})\n", encoding=ENCODING)
    report = Report()
    check_temp_links(root, report)
    return report.errors


def test_doc_cannot_link_to_temp_doc(tmp_path: Path) -> None:
    """A permanent doc that links to a temp doc gives an error, because the temp doc gets deleted."""
    assert temp_link_errors(tmp_path, PATH) == [f"{PATH}:1: links to a temp doc, which gets deleted: {TEMP_DOC}"]


def test_todo_can_link_to_temp_doc(tmp_path: Path) -> None:
    """TODO.md can link to a temp doc, because the item and the temp doc close in the same commit."""
    assert temp_link_errors(tmp_path, "TODO.md") == []


def test_temp_doc_can_link_to_temp_doc(tmp_path: Path) -> None:
    """A temp doc can link to another temp doc."""
    assert temp_link_errors(tmp_path, "OTHER.temp.md") == []
