import pytest
from werkzeug.exceptions import NotFound

from app import parse_id


def should_parse_when_decimal():
    value = "12"
    result = parse_id(value)
    assert result == 12


def should_accept_when_at_limit():
    maximum = 2**63 - 1
    result = parse_id(str(maximum))
    assert result == maximum


def should_reject_when_over_limit():
    value = str(2**63)
    with pytest.raises(NotFound):
        parse_id(value)
