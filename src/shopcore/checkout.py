from shopcore.discounts import apply_discount
from shopcore.models import CartItem
from shopcore.pricing import calculate_total
from shopcore.shipping import calculate_shipping_costs


def calculate_checkout_total(items: list[CartItem], code: str) -> float:
    total = calculate_total(items)
    discounted_total = apply_discount(total, code)
    shipping_costs = calculate_shipping_costs(discounted_total)

    return discounted_total + shipping_costs
