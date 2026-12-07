import pytest

from shopcore.checkout import calculate_checkout_total
from shopcore.models import CartItem


@pytest.fixture
def sample_cart():
    return [
        CartItem(price=10, quantity=2),
        CartItem(price=5, quantity=3),
    ]


def test_checkout_with_discount(sample_cart):
    assert calculate_checkout_total(sample_cart, "SAVE10") == pytest.approx(36.40)


def test_checkout_with_unknown_code(sample_cart):
    assert calculate_checkout_total(sample_cart, "UNKNOWN") == pytest.approx(39.90)


def test_discount_can_cause_shipping_costs():
    items = [CartItem(price=25, quantity=2)]

    assert calculate_checkout_total(items, "SAVE10") == pytest.approx(49.90)


def test_free_shipping_after_discount():
    items = [CartItem(price=30, quantity=2)]

    assert calculate_checkout_total(items, "SAVE10") == pytest.approx(54.00)


def test_empty_cart():
    assert calculate_checkout_total([], "SAVE10") == 0


def test_invalid_item_is_rejected():
    items = [CartItem(price=10, quantity=-2)]

    with pytest.raises(ValueError):
        calculate_checkout_total(items, "SAVE10")
