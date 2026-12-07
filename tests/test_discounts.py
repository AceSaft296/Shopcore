import pytest

from shopcore.discounts import apply_discount


def test_save10_discount():
    assert apply_discount(100, "SAVE10") == pytest.approx(90)


def test_save10_case_insensitive():
    assert apply_discount(100, "save10") == pytest.approx(90)
    assert apply_discount(100, "SaVe10") == pytest.approx(90)


def test_unknown_code():
    assert apply_discount(100, "UNKNOWN") == 100


def test_zero_total():
    assert apply_discount(0, "SAVE10") == 0


def test_negative_total():
    with pytest.raises(ValueError):
        apply_discount(-10, "SAVE10")


def test_discount_on_multiple_items():
    assert apply_discount(35, "SAVE10") == pytest.approx(31.50)
