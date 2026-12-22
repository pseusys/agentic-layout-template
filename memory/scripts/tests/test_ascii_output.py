"""Tests for the rule that the scripts print only printable ASCII: the source, the escape, and a run on an ASCII console."""

from os import environ
from pathlib import Path
from subprocess import run
from sys import executable

from verify_memory import ENCODING, MEMORY_DIR, printable

SCRIPTS = Path(__file__).resolve().parent.parent
# A file name with a character outside ASCII, and the escape that the scripts print for it.
# The character has no decomposed form, so each file system gives back the same name.
NON_ASCII_NAME = "\u03c0.md"
ESCAPED_NAME = "\\u03c0.md"
# A strict ASCII console fails on each other character, as a cp1252 console on Windows fails on most of them.
ASCII_CONSOLE = {**environ, "PYTHONIOENCODING": "ascii"}


def run_script(script: str, root: Path) -> str:
    """Run one script on root, with an ASCII console, and return its standard output."""
    result = run([executable, str(SCRIPTS / script), "--root", str(root)], capture_output=True, encoding="ascii", env=ASCII_CONSOLE, check=False)
    assert "Traceback" not in result.stderr, result.stderr
    return result.stdout


def memory_file(root: Path, name: str, text: str) -> None:
    """Write one file into the memory/ directory under root."""
    (root / MEMORY_DIR).mkdir(exist_ok=True)
    (root / MEMORY_DIR / name).write_text(text, encoding=ENCODING)


def test_script_sources_are_ascii() -> None:
    """Each script and test is ASCII, so each message and help text that a script contains is ASCII too."""
    sources = sorted(SCRIPTS.rglob("*.py"))
    assert sources
    assert [path.name for path in sources if not path.read_bytes().isascii()] == []


def test_printable_escapes_each_other_character() -> None:
    """A character outside printable ASCII and line breaks becomes its Python escape."""
    assert printable("\u00fcber \u2014 \x1b\n") == "\\xfcber \\u2014 \\x1b\n"


def test_check_ste_escapes_a_file_name(tmp_path: Path) -> None:
    """A finding in a file with a name outside ASCII prints on an ASCII console."""
    memory_file(tmp_path, NON_ASCII_NAME, "Utilize the script.\n")
    assert f"{MEMORY_DIR}/{ESCAPED_NAME}:1:" in run_script("check_ste.py", tmp_path)


def test_verify_memory_escapes_a_link_target(tmp_path: Path) -> None:
    """A broken link to a name outside ASCII prints on an ASCII console."""
    memory_file(tmp_path, "doc.md", f"[doc]({NON_ASCII_NAME})\n")
    assert f"link does not resolve: {ESCAPED_NAME}" in run_script("verify_memory.py", tmp_path)
