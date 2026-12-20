from decimal import ROUND_HALF_UP, Decimal

KOBO = Decimal("0.01")


def quote(courier, weight_kg, distance_km, express=False):
    """Delivery fee in naira for one parcel."""
    weight_kg = Decimal(str(weight_kg))
    distance_km = Decimal(str(distance_km))

    if courier == "gig":
        fee = Decimal("1500") + weight_kg * Decimal("250")
        if distance_km > 50:
            fee += (distance_km - 50) * Decimal("20")
        if express:
            fee = fee * Decimal("1.5")
    elif courier == "dhl":
        fee = Decimal("4000") + weight_kg * Decimal("600") + distance_km * Decimal("15")
        if express:
            fee += Decimal("2500")
    elif courier == "kwik":
        if distance_km > 40:
            raise ValueError("kwik only delivers within 40 km")
        fee = Decimal("1000") + distance_km * Decimal("45")
        if weight_kg > 5:
            fee += (weight_kg - 5) * Decimal("300")
        if express:
            fee = fee * Decimal("1.3")
    elif courier == "sendbox":
        fee = max(Decimal("2000"), weight_kg * Decimal("400") + distance_km * Decimal("10"))
        if express:
            fee = fee * Decimal("1.4")
    else:
        raise ValueError(f"unknown courier: {courier}")

    return fee.quantize(KOBO, rounding=ROUND_HALF_UP)
