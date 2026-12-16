import pytest

from app.pricing import apply_discount


def test_no_discount():
    assert apply_discount(100, 0) == 100


def test_half_price():
    assert apply_discount(80, 50) == 40


@pytest.mark.parametrize("percent", [-1, 101])
def test_invalid_percent(percent):
    with pytest.raises(ValueError):
        apply_discount(10, percent)


@pytest.mark.skip(reason="demonstrates skipped-test reporting")
def test_currency_rounding():
    pass
