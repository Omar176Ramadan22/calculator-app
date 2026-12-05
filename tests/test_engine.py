import pytest

from calculator.engine import CalcError, calculate


def test_add():
    assert calculate("2+3") == "5"


def test_order_of_operations():
    assert calculate("2+3*4") == "14"


def test_brackets():
    assert calculate("(2+3)*4") == "20"


def test_decimals():
    assert calculate("0.1+0.2") == "0.3"


def test_division():
    assert calculate("7/2") == "3.5"


def test_negative_numbers():
    assert calculate("-5+2") == "-3"
    assert calculate("3*-2") == "-6"


def test_percent():
    assert calculate("50%") == "0.5"
    assert calculate("200*10%") == "20"


def test_screen_symbols():
    assert calculate("6×2÷3−1") == "3"


def test_divide_by_zero():
    with pytest.raises(CalcError):
        calculate("5/0")


def test_bad_input():
    for text in ["", "2+", "(2+3", "2..3", "abc", "2)"]:
        with pytest.raises(CalcError):
            calculate(text)
