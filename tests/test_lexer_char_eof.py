import pytest

from lateralus_lang.lexer import LexError, TK, lex


@pytest.mark.parametrize("source", ["'", "'\\", "'a"])
def test_incomplete_char_literals_raise_lex_error(source):
    with pytest.raises(LexError, match="Unterminated char literal"):
        lex(source, "demo.ltl")


def test_valid_escaped_char_still_tokenizes():
    token = lex("'\\n'")[0]
    assert token.kind is TK.CHAR
    assert token.value == "\n"
