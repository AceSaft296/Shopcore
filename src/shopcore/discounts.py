def apply_discount(total: float, code: str) -> float:
    if total < 0:
        raise ValueError("Total cannot be negative")

    if code.upper() == "SAVE10":
        return total * 0.9

    return total
