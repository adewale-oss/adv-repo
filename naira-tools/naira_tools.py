"""Small helpers for working with naira amounts."""
from decimal import ROUND_DOWN, ROUND_HALF_UP, Decimal

VAT_RATE = Decimal("0.075")
KOBO = Decimal("0.01")


def parse_naira(text):
    """'₦1,234.50', 'NGN 1,234.50' or '1234.5' -> Decimal('1234.50')"""
    cleaned = str(text).replace("₦", "").replace("NGN", "").replace(",", "").strip()
    return Decimal(cleaned).quantize(KOBO, rounding=ROUND_HALF_UP)


def format_naira(amount):
    """Decimal('1234567.5') -> 'NGN 1,234,567.50'"""
    amount = Decimal(str(amount))
    sign = "-" if amount < 0 else ""
    return f"{sign}NGN {abs(amount):,.2f}"


def add_vat(amount):
    """Price plus 7.5% VAT, rounded to the kobo."""
    return (Decimal(str(amount)) * (1 + VAT_RATE)).quantize(KOBO, rounding=ROUND_HALF_UP)


def split_bill(total, people):
    """Split a bill so the shares add up exactly to the total."""
    if people < 1:
        raise ValueError("people must be at least 1")
    total = Decimal(str(total)).quantize(KOBO)
    share = (total / people).quantize(KOBO, rounding=ROUND_DOWN)
    shares = [share] * people
    leftover = total - share * people
    i = 0
    while leftover > 0:
        shares[i] += KOBO
        leftover -= KOBO
        i += 1
    return shares
