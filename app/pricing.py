"""Tiny sample module so the demo pipeline has real tests to report."""


def apply_discount(price: float, percent: float) -> float:
    if price < 0:
        raise ValueError("price must be >= 0")
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return round(price * (1 - percent / 100), 2)
