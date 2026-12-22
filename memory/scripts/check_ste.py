#!/usr/bin/env python3
"""Check the prose of the repository for common breaks of the STE rule.

The STE rule is in memory/dos-and-donts.md. No tool checks STE completely, so
this script checks only the parts that a script can check with few false
findings:

  1. length         a sentence has more than 25 words (STE 6.3)
  2. contractions   a word such as "don't" or "it's" (STE 4.2)
  3. words          a word that this repository replaces, such as "e.g." or "utilize" (STE 1.1, GR-6)
  4. phrasal verbs  a verb such as "turn on" or "find out" (STE 9.3)

Each message gives the number of its STE rule. The script counts words as STE
does (STE 8.5, 8.6). A quote counts as one word. Text in parentheses also counts
as one word, and it is a sentence of its own.

It reads the prose of Markdown files, also their HTML comments. It also reads
the comments and docstrings of Python files, and the full-line comments of
TOML, YAML and JSONC files. Consecutive comment lines join into one text, so a
sentence can continue on the next line.

It does not check code spans, code blocks, tables or indented example lines.
The contraction, word and phrasal-verb checks also skip quoted text, because
quotes often hold examples.

The findings are warnings. They make the run fail only with --strict.

Run it from the root of the repository:

    python memory/scripts/check_ste.py
    python memory/scripts/check_ste.py --strict   # warnings also fail
    python memory/scripts/check_ste.py --github   # GitHub Actions annotations
    python memory/scripts/check_ste.py --exempt 'docs/*'
"""

from __future__ import annotations

from argparse import ArgumentParser
from ast import AsyncFunctionDef, ClassDef, FunctionDef, Module, get_docstring, parse
from ast import walk as walk_tree
from dataclasses import dataclass
from fnmatch import fnmatch
from io import StringIO
from os import walk
from pathlib import Path
from re import IGNORECASE
from re import compile as re_compile
from sys import stderr
from tokenize import COMMENT, generate_tokens

from verify_memory import EXIT_MISUSE, EXIT_OK, EXIT_PROBLEMS, MEMORY_DIR, printable, skipped

ENCODING = "utf-8"
MAX_WORDS = 25
MARKDOWN_SUFFIX = ".md"
PYTHON_SUFFIX = ".py"
PYTHON_COMMENT = "#"
# The marker of a full-line comment, for each file type that the script reads.
LINE_COMMENT_MARKERS = {".toml": "#", ".yaml": "#", ".yml": "#", ".jsonc": "//"}
# A comment line that starts with this indent after its marker is an example.
EXAMPLE_INDENT = "  "

# Each word that this repository replaces: its replacement (None means "delete it"), and its STE rule.
REPLACED_WORDS: dict[str, tuple[str | None, str]] = {"e.g.": ("for example", "GR-6"), "i.e.": ("that is", "GR-6"), "etc.": ("a complete list", "GR-6"), "via": ("through", "1.1"), "utilize": ("use", "1.1"), "utilise": ("use", "1.1"), "leverage": ("use", "1.1"), "ensure": ("make sure", "1.1"), "whilst": ("while", "1.1"), "hence": ("thus", "1.1"), "actually": (None, "1.1"), "basically": (None, "1.1"), "really": (None, "1.1"), "simply": (None, "1.1"), "just": (None, "1.1")}
# Each phrasal verb that this repository replaces (STE 9.3): a pattern for its forms, and the approved verb.
PHRASAL_VERBS: dict[str, str] = {r"carr(?:y|ies|ied|ying) out": "do", r"fill(?:s|ed|ing)? in": "write", r"f(?:ind|inds|ound|inding) out": "find", r"turn(?:s|ed|ing)? on": "activate", r"turn(?:s|ed|ing)? off": "deactivate"}
TRAILING_PUNCTUATION = ".,;:"

FENCE = re_compile(r"^\s*(?:```|~~~)")
TABLE_ROW = re_compile(r"^\s*\|")
HEADING = re_compile(r"^\s*#")
KEYWORDS_LINE = re_compile(r"^\*keywords:\*")
LIST_MARKER = re_compile(r"^\s*(?:[-*+]|\d+\.)\s+")
CODE_SPAN = re_compile(r"`[^`]*`")
LINK = re_compile(r"\[([^\]]*)\]\([^)]*\)")
COMMENT_MARKS = re_compile(r"<!--|-->")
TAG = re_compile(r"<[^>\s][^>]*>")
URL = re_compile(r"https?://\S+")
QUOTE = re_compile(r'"[^"]*"')
PARENTHESES = re_compile(r"\(([^()]*)\)")
PHRASAL_VERB_PATTERNS = [(re_compile(rf"\b{pattern}\b", IGNORECASE), verb) for pattern, verb in PHRASAL_VERBS.items()]
WORD = re_compile(r"[A-Za-z0-9][A-Za-z0-9_'.-]*")
SENTENCE_END = re_compile(r"(?<=[.!?])\s+")
CONTRACTION = re_compile(r"\b[A-Za-z]+(?:n't|'re|'ve|'ll|'d|'m)\b|\b(?:it|that|there|what|let|here|who)'s\b", IGNORECASE)
# A code span counts as one word: a technical name.
CODE_WORD = " X "


@dataclass(frozen=True)
class Unit:
    """A piece of prose, with the file and the line where it starts."""

    path: str
    line: int
    text: str


@dataclass(frozen=True)
class Finding:
    """One break of the STE rule, at a line of a file."""

    path: str
    line: int
    message: str


def markdown_units(rel: str, text: str) -> list[Unit]:
    """Return the prose lines of a Markdown file, without code blocks, tables and headings."""
    units: list[Unit] = []
    in_fence = False
    for number, line in enumerate(text.splitlines(), start=1):
        if FENCE.match(line):
            in_fence = not in_fence
            continue
        if in_fence or not line.strip() or TABLE_ROW.match(line) or HEADING.match(line) or KEYWORDS_LINE.match(line):
            continue
        units.append(Unit(rel, number, LIST_MARKER.sub("", line)))
    return units


def docstring_units(rel: str, text: str) -> list[Unit]:
    """Return the paragraphs of the docstrings in a Python file, without indented example lines."""
    units: list[Unit] = []
    for node in walk_tree(parse(text)):
        if not isinstance(node, Module | ClassDef | FunctionDef | AsyncFunctionDef):
            continue
        docstring = get_docstring(node, clean=True)
        if not docstring:
            continue
        first_line = node.body[0].lineno
        paragraph: list[str] = []
        start = first_line
        for offset, line in enumerate([*docstring.splitlines(), ""]):
            if line.strip() and not line.startswith(" "):
                if not paragraph:
                    start = first_line + offset
                paragraph.append(line.strip())
                continue
            if paragraph:
                units.append(Unit(rel, start, " ".join(paragraph)))
                paragraph = []
    return units


def python_comment_units(rel: str, text: str) -> list[Unit]:
    """Return the comments of a Python file; consecutive full-line comments join into one text."""
    units: list[Unit] = []
    group: list[str] = []
    start = 0
    last_line = 0
    for token in generate_tokens(StringIO(text).readline):
        if token.type != COMMENT:
            continue
        number = token.start[0]
        body = token.string.removeprefix(PYTHON_COMMENT)
        full_line = token.line.strip().startswith(PYTHON_COMMENT)
        if group and (not full_line or number != last_line + 1 or not body.strip() or body.startswith(EXAMPLE_INDENT)):
            units.append(Unit(rel, start, " ".join(group)))
            group = []
        if not body.strip() or body.startswith(EXAMPLE_INDENT):
            continue
        if not full_line:
            units.append(Unit(rel, number, body.strip()))
            continue
        if not group:
            start = number
        group.append(body.strip())
        last_line = number
    if group:
        units.append(Unit(rel, start, " ".join(group)))
    return units


def line_comment_units(rel: str, text: str, marker: str) -> list[Unit]:
    """Return the full-line comments of a config file; consecutive comment lines join into one text."""
    units: list[Unit] = []
    group: list[str] = []
    start = 0
    for number, line in enumerate([*text.splitlines(), ""], start=1):
        stripped = line.lstrip()
        body = stripped.removeprefix(marker) if stripped.startswith(marker) else None
        if body is None or not body.strip() or body.startswith(EXAMPLE_INDENT):
            if group:
                units.append(Unit(rel, start, " ".join(group)))
                group = []
            continue
        if not group:
            start = number
        group.append(body.strip())
    return units


def file_units(root: Path, rel: str) -> list[Unit]:
    """Return the prose units of one file, by the type of the file."""
    text = (root / rel).read_text(encoding=ENCODING)
    suffix = Path(rel).suffix
    if suffix == MARKDOWN_SUFFIX:
        return markdown_units(rel, text)
    if suffix == PYTHON_SUFFIX:
        return docstring_units(rel, text) + python_comment_units(rel, text)
    return line_comment_units(rel, text, LINE_COMMENT_MARKERS[suffix])


def prose_files(root: Path, exempt: list[str]) -> list[str]:
    """Return each file that the script reads, as a path relative to root, with / separators."""
    suffixes = {MARKDOWN_SUFFIX, PYTHON_SUFFIX, *LINE_COMMENT_MARKERS}
    found: list[str] = []
    for dirpath, dirnames, filenames in walk(root):
        dirnames[:] = [name for name in dirnames if not skipped(name)]
        for name in filenames:
            rel = Path(dirpath, name).relative_to(root).as_posix()
            if Path(name).suffix in suffixes and not any(fnmatch(rel, pattern) for pattern in exempt):
                found.append(rel)
    return sorted(found)


def replacement_message(word: str) -> str:
    """Return the message for a replaced word, with its replacement and its STE rule."""
    replacement, rule = REPLACED_WORDS[word]
    if replacement is None:
        return f'"{word}" - delete it [STE {rule}]'
    return f'"{word}" - write "{replacement}" [STE {rule}]'


def check_unit(unit: Unit, max_words: int) -> tuple[int, list[Finding]]:
    """Return the number of sentences in a unit, and the STE findings in it."""
    text = CODE_SPAN.sub(CODE_WORD, unit.text)
    text = LINK.sub(r"\1", text)
    text = COMMENT_MARKS.sub(" ", text)
    text = TAG.sub(CODE_WORD, text)
    text = URL.sub(CODE_WORD, text)
    findings: list[Finding] = []
    # A quote counts as one word. Text in parentheses also counts as one word, and it is a sentence of its own.
    counted = QUOTE.sub(CODE_WORD, text)
    parts = [PARENTHESES.sub(CODE_WORD, counted), *PARENTHESES.findall(counted)]
    sentences = [sentence for part in parts for sentence in SENTENCE_END.split(part) if WORD.search(sentence)]
    for sentence in sentences:
        words = WORD.findall(sentence)
        if len(words) > max_words:
            findings.append(Finding(unit.path, unit.line, f"{len(words)} words in one sentence (limit {max_words}) [STE 6.3]"))
    unquoted = QUOTE.sub(" ", text)
    findings.extend(Finding(unit.path, unit.line, f'contraction "{match.group(0)}" [STE 4.2]') for match in CONTRACTION.finditer(unquoted))
    findings.extend(Finding(unit.path, unit.line, f'phrasal verb "{match.group(0)}" - write "{verb}" [STE 9.3]') for pattern, verb in PHRASAL_VERB_PATTERNS for match in pattern.finditer(unquoted))
    for word in WORD.findall(unquoted):
        key = word.lower()
        if key not in REPLACED_WORDS:
            key = key.rstrip(TRAILING_PUNCTUATION)
        if key in REPLACED_WORDS:
            findings.append(Finding(unit.path, unit.line, replacement_message(key)))
    return len(sentences), findings


def main() -> int:
    """Parse the arguments, check every file, print the findings, and return an exit code."""
    parser = ArgumentParser(description="Check the prose of the repository for common breaks of the STE rule.")
    parser.add_argument("--root", default=".", help="the root of the repository (default: .)")
    parser.add_argument("--strict", action="store_true", help="warnings also make the run fail")
    parser.add_argument("--github", action="store_true", help="print the findings as GitHub Actions annotations")
    parser.add_argument("--exempt", action="append", default=[], metavar="GLOB", help="a path glob that the check skips; you can repeat it")
    parser.add_argument("--max-words", type=int, default=MAX_WORDS, help=f"the word limit of a sentence (default: {MAX_WORDS})")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not (root / MEMORY_DIR).is_dir():
        print(printable(f"no {MEMORY_DIR}/ directory under {root}; run from the repository root"), file=stderr)
        return EXIT_MISUSE

    files = prose_files(root, args.exempt)
    sentences = 0
    findings: list[Finding] = []
    for rel in files:
        for unit in file_units(root, rel):
            count, unit_findings = check_unit(unit, args.max_words)
            sentences += count
            findings.extend(unit_findings)

    for finding in sorted(findings, key=lambda item: (item.path, item.line)):
        if args.github:
            print(printable(f"::warning file={finding.path},line={finding.line}::{finding.message}"))
        else:
            print(printable(f"warn   {finding.path}:{finding.line}: {finding.message}"))
    print(printable(f"ok     checked {sentences} sentences in {len(files)} files"))
    print(printable(f"\n{len(findings)} warnings"))

    if args.strict and findings:
        return EXIT_PROBLEMS
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
