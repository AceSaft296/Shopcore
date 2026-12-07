FREE_SHIPPING_THRESHOLD = 50
SHIPPING_COSTS = 4.90


def calculate_shipping_costs(total_price: float) -> float:
    if total_price < 0:
        raise ValueError("Total price cannot be negative")

    if total_price == 0:
        return 0

    if total_price >= FREE_SHIPPING_THRESHOLD:
        return 0

    return SHIPPING_COSTS
