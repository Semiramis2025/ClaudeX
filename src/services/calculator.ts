export function calculateTax(amount, taxRate = 0.18) {
  return amount * taxRate;
}

export function calculateTotal(items) {
  let total = 0;
  for (const item of items) {
    total += item.price * item.quantity;
  }
  return total;
}

export function applyDiscount(total, discountPercent) {
  return total - (total * discountPercent / 100);
}

export function calculateShipping(weight, distance) {
  const baseCost = 10;
  const perKg = 2.5;
  const perKm = 0.1;
  return baseCost + (weight * perKg) + (distance * perKm);
}

export function formatCurrency(amount, currency = "TRY") {
  if (currency === "TRY") {
    return `₺${amount.toLocaleString("tr-TR", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
  } else if (currency === "USD") {
    return `$${amount.toLocaleString("en-US", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
  } else if (currency === "EUR") {
    return `€${amount.toLocaleString("de-DE", { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`;
  }
  return `${amount.toFixed(2)} ${currency}`;
}

export function calculateDiscount(price: number, customerType: string,
                                  coupon?: string): number {
  if (price <= 0) {
    throw new Error("Price must be positive");
  }

  let discount = 0.0;
  if (customerType === "premium") {
    discount = 0.15;
  } else if (customerType === "vip") {
    discount = 0.25;
  }

  if (coupon === "SUMMER2024") {
    discount += 0.10;
  }

  return Math.round(price * (1 - discount) * 100) / 100;
}
