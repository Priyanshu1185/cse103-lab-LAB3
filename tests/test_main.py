import pytest

from src.main import make_greeting


def test_make_greeting():
    assert make_greeting("Priyanshu") == "Hello, Priyanshu!"


def test_make_greeting_trims_spaces():
    assert make_greeting("  Priyanshu  ") == "Hello, Priyanshu!"


def test_make_greeting_rejects_empty_name():
    with pytest.raises(ValueError):
        make_greeting("   ")
