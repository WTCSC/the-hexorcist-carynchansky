import pytest
from hexorcist import to_decimal, from_decimal



def test_to_decimal_base16():
    assert to_decimal("C7", 16) == 199

def test_to_decimal_base2():
    assert to_decimal("11001000", 2) == 200

def test_to_decimal_base10():
    assert to_decimal("42", 10) == 42

def test_to_decimal_base36():
    assert to_decimal("Z", 36) == 35



def test_from_decimal_base16():
    assert from_decimal(199, 16) == "C7"

def test_from_decimal_base2():
    assert from_decimal(200, 2) == "11001000"

def test_from_decimal_base10():
    assert from_decimal(42, 10) == "42"

def test_from_decimal_base36():
    assert from_decimal(35, 36) == "Z"


@pytest.mark.parametrize("num,base", [
    ("C7", 16),
    ("101010", 2),
    ("12345", 10),
    ("Z", 36),
])
def test_round_trip(num,base):
    dec = to_decimal(num, base)
    result = from_decimal(dec, base)
    assert result.upper() == num.upper()



def test_zero_case():
    assert to_decimal("0", 2) == 0
    assert from_decimal(0, 16) == "0"

def test_single_digit():
    assert to_decimal("5", 8) == 5
    assert from_decimal(5, 8) == "5"

def test_lowercase_input():
    assert to_decimal("c7", 16) == 199  
