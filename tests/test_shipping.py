import pytest

from shopcore.shipping import calculate_shipping_costs


@pytest.mark.parametrize(
    "total_price, expected",
    [
        (0, 0),
        (0.01, 4.90),
        (25, 4.90),
        (49.99, 4.90),
        (50, 0),
        (50.01, 0),
        (120, 0),
    ],
)
def test_shipping_costs(total_price, expected):
    assert calculate_shipping_costs(total_price) == pytest.approx(expected)


def test_negative_total_is_rejected():
    with pytest.raises(ValueError):
        calculate_shipping_costs(-1)
