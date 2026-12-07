import pytest

from shopcore.models import CartItem
from shopcore.pricing import calculate_total


def test_calculate_total():

    items = [CartItem(price=10, quantity=2)]

    result = calculate_total(items)

    assert result == 20


def test_empty_cart():
    items = []

    result = calculate_total(items)

    assert result == 0


def test_negative_quantity_is_rejected():
    items = [CartItem(price=10, quantity=-2)]

    with pytest.raises(ValueError):
        calculate_total(items)


def test_negative_price_is_rejected():
    items = [CartItem(price=-10, quantity=2)]

    with pytest.raises(ValueError):
        calculate_total(items)


@pytest.mark.parametrize(
    "items, expected",
    [
        ([CartItem(price=10, quantity=2)], 20),
        ([CartItem(price=5, quantity=3)], 15),
        ([CartItem(price=0, quantity=10)], 0),
        ([CartItem(price=2.5, quantity=4)], 10),
        ([CartItem(price=10, quantity=2), CartItem(price=5, quantity=3)], 35),
    ],
)
def test_valid_carts(items, expected):
    result = calculate_total(items)
    assert result == expected
