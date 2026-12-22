#!/usr/bin/env python3
"""Verify the knowledge base, and the rule of one sentence per line in Markdown.

Checks, in order:

  1. links      each relative link in a tracked .md file resolves to a real path
  2. index      memory/README.md lists each memory doc, and only real ones
  3. keywords   memory/keywords.md routes to each memory doc, and only real ones
  4. header     each memory doc has a *keywords:* line near its title
  5. temp docs  only TODO.md and other temp docs link to a temp doc (*.temp.md)
  6. style      one sentence on each line of Markdown; markdownlint checks the other rules

Structural problems (1-5) are errors, and they make the run fail.
Style problems (6) are warnings, unless you add --strict.

--style-exempt removes a path from check 6 only; checks 1-5 still run on all files.

The output is printable ASCII, so that the script runs on every console. Each
other character prints as its Python escape, also in a file name or a link.

The script uses only the standard library, by the rule in
memory/automation-scripts.md. It follows the Python rules in
memory/coding-guidelines.md, which
`ruff check --config memory/scripts/ruff.toml memory/scripts/` enforces.

Run it from the root of the repository:

    python memory/scripts/verify_memory.py
    python memory/scripts/verify_memory.py --strict   # style problems also fail
    python memory/scripts/verify_memory.py --quiet    # only errors, no summary
    python memory/scripts/verify_memory.py --fix      # split lines with more than one sentence, then exit
    python memory/scripts/verify_memory.py --strict --style-exempt 'docs/*'
"""

from __future__ import annotations

from argparse import ArgumentParser
from fnmatch import fnmatch
from os import sep, walk
from os.path import normpath
from pathlib import Path
from re import IGNORECASE, MULTILINE, Match
from re import compile as re_compile
from sys import stderr

# `compile` has an alias above, because a builtin has the same name.

ENCODING = "utf-8"
NEWLINE = "\n"
POSIX_SEP = "/"
MARKDOWN_SUFFIX = ".md"
# A temp doc gets deleted when its work closes. Only TODO.md and other temp docs can link to it.
TEMP_SUFFIX = ".temp.md"
TEMP_LINKERS = {"TODO.md"}

MEMORY_DIR = "memory"
INDEX_FILENAME = "README.md"
KEYWORDS_FILENAME = "keywords.md"
MEMORY_INDEX = f"{MEMORY_DIR}{POSIX_SEP}{INDEX_FILENAME}"
KEYWORD_INDEX = f"{MEMORY_DIR}{POSIX_SEP}{KEYWORDS_FILENAME}"

# Directories with Markdown files that are not part of the knowledge base itself.
# The index lists the archived changelogs as one group, not file by file.
UNINDEXED_DIRS = {"changelog-archive", "scripts", "experiments"}
SKIP_TREE = {".git", "node_modules", "__pycache__", ".mypy_cache", ".pytest_cache", ".ruff_cache"}
# Virtualenvs can have any name (venv, .venv, .venv312, venv-3.12), so the
# script finds them by prefix and does not list them. If it walked into one, it
# would check the README of each installed package as a knowledge-base document.
VENV_PREFIXES = ("venv", ".venv")

# A knowledge-base document is directly in memory/, so its path has exactly two
# segments; a deeper path is in a subdirectory.
MEMORY_DOC_DEPTH = 2
# The number of lines at the start of a document that can hold its *keywords:* line.
KEYWORDS_HEADER_LINES = 8

EXIT_OK = 0
EXIT_PROBLEMS = 1
EXIT_MISUSE = 2

LINK = re_compile(r"(?<!\!)\[[^\]]*\]\(([^)\s]+?)(?:#[^)]*)?\)")
EXTERNAL_SCHEME = re_compile(r"^[a-z][a-z0-9+.-]*:", IGNORECASE)
FENCE = re_compile(r"^\s*(?:```|~~~)")
TABLE_ROW = re_compile(r"^\s*\|")
INLINE_CODE = re_compile(r"`[^`]*`")
LEADING_EMPHASIS = re_compile(r"^\s*[*_]{1,2}")
# A bullet, or an ordinal such as "3.", "2b.", "I1." or "A4.", at the start of a line.
ORDINAL = re_compile(r"^\s*(?:[-*+]|[A-Za-z]{0,2}\d+[a-z]?\.|\d+\.)\s+")
ABBREV = re_compile(r"(?:e\.g|i\.e|etc|vs|cf|approx|al|resp|Dr|Mr|Mrs|Ms|No|Fig|Sec|Ch|St|Inc|Ltd|Jr|Sr|a\.m|p\.m)\.$", IGNORECASE)
SENTENCE_BREAK = re_compile(r"""[.!?]["')\]]?\s+(?=["'(\[]?[A-Z])""")
KEYWORDS_LINE = re_compile(r"^\*keywords:\*\s+\S.*$", MULTILINE)


def printable(text: str) -> str:
    r"""Return text with each character outside printable ASCII and line breaks as its Python escape, such as \u2014."""
    return "".join(char if char == NEWLINE or " " <= char <= "~" else char.encode("unicode_escape").decode("ascii") for char in text)


def blank(match: Match[str]) -> str:
    """Replace a match with spaces, so that later offsets still agree with the source."""
    return " " * len(match.group(0))


class Report:
    """Collect the problems that the checks find, and the checks that passed."""

    def __init__(self) -> None:
        """Start with no records."""
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.passed: list[str] = []

    def error(self, where: str, message: str) -> None:
        """Record a structural problem, which makes the run fail."""
        self.errors.append(f"{where}: {message}")

    def warn(self, where: str, message: str) -> None:
        """Record a style problem, which makes the run fail only with --strict."""
        self.warnings.append(f"{where}: {message}")

    def ok(self, message: str) -> None:
        """Record a check that passed, for the summary at the end."""
        self.passed.append(message)


def skipped(name: str) -> bool:
    """Return True if a directory is outside the knowledge base, so that the walk skips it."""
    return name in SKIP_TREE or name.startswith(VENV_PREFIXES)


def markdown_files(root: Path) -> list[str]:
    """Return each Markdown file in the tree, as a path relative to root, with / separators."""
    found: list[str] = []
    for dirpath, dirnames, filenames in walk(root):
        dirnames[:] = [name for name in dirnames if not skipped(name)]
        found.extend(Path(dirpath, name).relative_to(root).as_posix() for name in filenames if name.endswith(MARKDOWN_SUFFIX))
    return sorted(found)


def memory_docs(root: Path) -> list[str]:
    """Return the knowledge-base documents that must appear in both indexes."""
    docs: list[str] = []
    for rel in markdown_files(root):
        parts = rel.split(POSIX_SEP)
        if parts[0] != MEMORY_DIR:
            continue
        if parts[-1] == INDEX_FILENAME and len(parts) == MEMORY_DOC_DEPTH:
            continue  # the index does not list itself
        if len(parts) > MEMORY_DOC_DEPTH and parts[1] in UNINDEXED_DIRS:
            continue
        docs.append(rel)
    return docs


def read(root: Path, rel: str) -> str:
    """Return the full text of one file, from its path relative to the root of the repository."""
    return (root / rel).read_text(encoding=ENCODING)


def check_links(root: Path, report: Report) -> None:
    """Check that each relative link in a Markdown file points to something that exists."""
    checked = 0
    for rel in markdown_files(root):
        text = read(root, rel)
        base = (root / rel).parent
        for match in LINK.finditer(text):
            target = match.group(1)
            if EXTERNAL_SCHEME.match(target) or target.startswith("#"):
                continue  # an anchor in the same file is not a file path, so there is nothing to resolve.
            checked += 1
            if not (base / target).exists():
                line = text.count(NEWLINE, 0, match.start()) + 1
                report.error(f"{rel}:{line}", f"link does not resolve: {target}")
    report.ok(f"{checked} internal links resolve")


def linked_docs(root: Path, index_rel: str) -> set[str]:
    """Return the documents that an index file links to, as repository-relative paths."""
    # This uses normpath, not a Path method, because the ".." parts must collapse
    # without access to the file system. The pathlib module has no method for that. The
    # output of normpath uses the native separator, so the code below replaces sep
    # with POSIX_SEP, to agree with the POSIX strings of markdown_files().
    base = Path(index_rel).parent
    linked: set[str] = set()
    for match in LINK.finditer(read(root, index_rel)):
        target = match.group(1)
        if EXTERNAL_SCHEME.match(target):
            continue
        linked.add(normpath(base / target).replace(sep, POSIX_SEP))
    return linked


def check_index(root: Path, index_rel: str, report: Report) -> None:
    """Check that this index links to each memory document."""
    if not (root / index_rel).exists():
        report.error(index_rel, "index file is missing")
        return
    linked = linked_docs(root, index_rel)
    docs = memory_docs(root)
    missing = [doc for doc in docs if doc not in linked and doc != index_rel]
    for doc in missing:
        report.error(index_rel, f"does not route to {doc}")
    if not missing:
        report.ok(f"{index_rel} routes to all {len(docs)} memory docs")


def check_keywords_header(root: Path, report: Report) -> None:
    """Check that each memory document has a *keywords:* line near its title."""
    missing = 0
    for rel in memory_docs(root):
        head = NEWLINE.join(read(root, rel).splitlines()[:KEYWORDS_HEADER_LINES])
        if not KEYWORDS_LINE.search(head):
            missing += 1
            report.error(rel, f"no *keywords:* line in the first {KEYWORDS_HEADER_LINES} lines")
    if not missing:
        report.ok("every memory doc carries a *keywords:* line")


def check_temp_links(root: Path, report: Report) -> None:
    """Check that only TODO.md and other temp docs link to a temp doc, because the temp doc gets deleted."""
    found = 0
    for rel in markdown_files(root):
        if rel in TEMP_LINKERS or rel.endswith(TEMP_SUFFIX):
            continue
        text = read(root, rel)
        for match in LINK.finditer(text):
            target = match.group(1)
            if target.endswith(TEMP_SUFFIX):
                found += 1
                line = text.count(NEWLINE, 0, match.start()) + 1
                report.error(f"{rel}:{line}", f"links to a temp doc, which gets deleted: {target}")
    if not found:
        report.ok("only TODO.md and temp docs link to temp docs")


def sentence_breaks(line: str) -> list[int]:
    """Return the column offsets where a second sentence starts on the same line."""
    stripped = line.strip()
    if not stripped or stripped.startswith(("#", ">")) or TABLE_ROW.match(line):
        return []
    # Replace inline code, leading emphasis, and list or ordinal markers with
    # spaces, so that their punctuation and "1." do not look like a sentence end.
    body = INLINE_CODE.sub(blank, line)
    body = LEADING_EMPHASIS.sub(blank, body)
    body = ORDINAL.sub(blank, body)
    return [match.start() + 1 for match in SENTENCE_BREAK.finditer(body) if not ABBREV.search(body[: match.start() + 1].rstrip())]


def fix_sentence_breaks(root: Path, report: Report, exempt: list[str]) -> None:
    """Split each reported line at each `sentence_breaks` offset, in place, except in `exempt` paths.

    It uses the same detection as the warnings of `check_style`, so a fixed file
    gives no "two sentences on one line" warnings after the fix.
    It does not change fenced code blocks or `exempt` paths, for the same reason as `check_style`.
    """
    fixed_files = 0
    fixed_lines = 0
    for rel in markdown_files(root):
        if any(fnmatch(rel, pattern) for pattern in exempt):
            continue
        text = read(root, rel)
        lines = text.splitlines()
        out: list[str] = []
        in_fence = False
        changed = False
        for line in lines:
            if FENCE.match(line):
                in_fence = not in_fence
                out.append(line)
                continue
            breaks = [] if in_fence else sentence_breaks(line)
            if not breaks:
                out.append(line)
                continue
            changed = True
            fixed_lines += 1
            # Each offset is directly after the punctuation that ends a sentence, and
            # before a closing quote or parenthesis and the spaces that follow. So the
            # first piece is already clean, and it keeps its original indentation (for
            # example, the indentation of a nested list). Each later piece needs the
            # extra characters removed from both ends.
            start = 0
            for index, offset in enumerate(breaks):
                piece = line[start:offset]
                out.append(piece if index == 0 else piece.strip())
                start = offset
            out.append(line[start:].strip())
        if changed:
            fixed_files += 1
            (root / rel).write_text(NEWLINE.join(out) + NEWLINE, encoding=ENCODING)
    report.ok(f"reflowed {fixed_lines} lines across {fixed_files} files")


def check_style(root: Path, report: Report, exempt: list[str]) -> None:
    """Check the rule of one sentence per line in Markdown, except in `exempt` paths.

    A linter with a config file cannot express this rule, because it needs a sentence split.
    markdownlint checks all other Markdown rules.
    """
    checked = 0
    exempted = 0
    for rel in markdown_files(root):
        if any(fnmatch(rel, pattern) for pattern in exempt):
            exempted += 1
            continue
        checked += 1
        in_fence = False
        for number, line in enumerate(read(root, rel).splitlines(), start=1):
            if FENCE.match(line):
                in_fence = not in_fence
                continue
            breaks = [] if in_fence else sentence_breaks(line)
            if breaks:
                report.warn(f"{rel}:{number}", f"two sentences on one line (column {breaks[0]})")

    report.ok(f"markdown style checked ({checked} files, {exempted} exempt)")


def main() -> int:
    """Parse the arguments, run every check, print the report, and return an exit code."""
    parser = ArgumentParser(description="Verify the knowledge base and the markdown house rules.")
    parser.add_argument("--root", default=".", help="the root of the repository (default: .)")
    parser.add_argument("--strict", action="store_true", help="style problems also make the run fail")
    parser.add_argument("--style-exempt", action="append", default=[], metavar="GLOB", help="a path glob that only the style check skips; you can repeat it")
    parser.add_argument("--quiet", action="store_true", help="print only the problems")
    parser.add_argument("--fix", action="store_true", help="split lines with more than one sentence, in place, then exit")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not (root / MEMORY_DIR).is_dir():
        print(printable(f"no {MEMORY_DIR}/ directory under {root}; run from the repository root"), file=stderr)
        return EXIT_MISUSE

    if args.fix:
        report = Report()
        fix_sentence_breaks(root, report, args.style_exempt)
        for line in report.passed:
            print(printable(f"ok     {line}"))
        return EXIT_OK

    report = Report()
    check_links(root, report)
    check_index(root, MEMORY_INDEX, report)
    check_index(root, KEYWORD_INDEX, report)
    check_keywords_header(root, report)
    check_temp_links(root, report)
    check_style(root, report, args.style_exempt)

    for problem in report.errors:
        print(printable(f"error  {problem}"))
    for problem in report.warnings:
        print(printable(f"warn   {problem}"))

    if not args.quiet:
        for line in report.passed:
            print(printable(f"ok     {line}"))
        print(printable(f"{NEWLINE}{len(report.errors)} errors, {len(report.warnings)} warnings"))

    if report.errors or (args.strict and report.warnings):
        return EXIT_PROBLEMS
    return EXIT_OK


if __name__ == "__main__":
    raise SystemExit(main())
