def calculate_tax(amount, tax_rate=0.18):
    return amount * tax_rate


def calculate_total(items):
    total = 0
    for item in items:
        total += item["price"] * item["quantity"]
    return total


def apply_discount(total, discount_percent):
    return total - (total * discount_percent / 100)


def calculate_shipping(weight, distance):
    base_cost = 10
    per_kg = 2.5
    per_km = 0.1
    return base_cost + (weight * per_kg) + (distance * per_km)


def format_currency(amount, currency="TRY"):
    if currency == "TRY":
        return f"₺{amount:,.2f}"
    elif currency == "USD":
        return f"${amount:,.2f}"
    elif currency == "EUR":
        return f"€{amount:,.2f}"
    return f"{amount:,.2f} {currency}"


def calculate_discount(price: float, customer_type: str,
                       coupon: str = None) -> float:
    if price <= 0:
        raise ValueError("Price must be positive")

    discount = 0.0
    if customer_type == "premium":
        discount = 0.15
    elif customer_type == "vip":
        discount = 0.25

    if coupon == "SUMMER2024":
        discount += 0.10

    return round(price * (1 - discount), 2)
