"""Tests for check_ste.py: the STE word count, the rule numbers in the messages, and the phrasal verbs."""

from check_ste import MAX_WORDS, Unit, check_unit

PATH = "doc.md"
LINE = 1
# The number of words in a quote or in parentheses; any number above one shows the rule.
INNER_WORDS = 10


def plain_words(count: int) -> str:
    """Return a text of count plain words, without punctuation."""
    return " ".join(["word"] * count)


def messages(text: str) -> list[str]:
    """Return the messages of the findings for one line of prose."""
    _, findings = check_unit(Unit(PATH, LINE, text), MAX_WORDS)
    return [finding.message for finding in findings]


def length_message(count: int) -> str:
    """Return the message for a sentence of count words."""
    return f"{count} words in one sentence (limit {MAX_WORDS}) [STE 6.3]"


def test_quoted_text_counts_as_one_word() -> None:
    """A quote counts as one word of its sentence (STE 8.6)."""
    assert messages(f'{plain_words(MAX_WORDS - 1)} "{plain_words(INNER_WORDS)}".') == []


def test_text_in_parentheses_counts_as_one_word() -> None:
    """Text in parentheses counts as one word of the sentence that holds it (STE 8.5)."""
    assert messages(f"{plain_words(MAX_WORDS - 1)} ({plain_words(INNER_WORDS)}).") == []


def test_text_in_parentheses_is_a_sentence_of_its_own() -> None:
    """The words in parentheses make a separate sentence with its own limit (STE 8.5)."""
    assert messages(f"{plain_words(INNER_WORDS)} ({plain_words(MAX_WORDS + 1)}).") == [length_message(MAX_WORDS + 1)]


def test_long_sentence_gives_its_rule() -> None:
    """A sentence above the limit gives a finding with the number of the STE rule."""
    assert messages(f"{plain_words(MAX_WORDS + 1)}.") == [length_message(MAX_WORDS + 1)]


def test_contraction_gives_its_rule() -> None:
    """A contraction gives a finding with the number of the STE rule."""
    assert messages("It doesn't stop.") == ['contraction "doesn\'t" [STE 4.2]']


def test_replaced_word_gives_its_rule() -> None:
    """A word that is not approved gives its replacement and the number of the STE rule."""
    assert messages("Utilize the script.") == ['"utilize" - write "use" [STE 1.1]']


def test_latin_abbreviation_gives_its_recommendation() -> None:
    """A Latin abbreviation gives its replacement and the STE recommendation."""
    assert messages("Write one line, e.g. a command.") == ['"e.g." - write "for example" [STE GR-6]']


def test_approved_word_thus_gives_no_finding() -> None:
    """STE approves "thus", so the script does not replace it."""
    assert messages("Thus, the check stops.") == []


def test_hence_becomes_thus() -> None:
    """STE does not approve "hence", and "thus" has the same meaning."""
    assert messages("Hence, the check stops.") == ['"hence" - write "thus" [STE 1.1]']


def test_phrasal_verb_gives_its_replacement() -> None:
    """A phrasal verb in any form gives the approved verb and the number of the STE rule."""
    assert messages("The config turns on the rule.") == ['phrasal verb "turns on" - write "activate" [STE 9.3]']


def test_phrasal_verb_in_quotes_gives_no_finding() -> None:
    """A phrasal verb in a quote is an example, not an instruction."""
    assert messages('Do not write "find out".') == []
