import pytest
from parser import parse_literal

def test_valid_literal():
    assert parse_literal("[1, 2]") == [1, 2]

def test_reject_expression():
    with pytest.raises(ValueError):
        parse_literal("1 + 2")
