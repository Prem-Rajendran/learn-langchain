from enum import StrEnum

from langchain.tools import tool


class DISCOUNT_TIER(StrEnum):
    """Product Discount tiers."""

    GOLD = "GOLD"
    SILVER = "SILVER"
    BRONZE = "BRONZE"


CATALOG: dict[str, dict] = {
    "SKU-101": {"name": "ProBook 14 Laptop", "category": "laptop", "price": 1299.95},
    "SKU-102": {"name": "UltraSlim 15 Laptop", "category": "laptop", "price": 1599.00},
    "SKU-201": {
        "name": "Studio Wireless Headphones",
        "category": "headphones",
        "price": 149.99,
    },
    "SKU-202": {
        "name": "Noise-Canceling Flight Headphones",
        "category": "headphones",
        "price": 299.99,
    },
    "SKU-301": {
        "name": "Mechanical Gaming Keyboard",
        "category": "keyboard",
        "price": 85.55,
    },
}

DISCOUNT_PERCENTAGE: dict[DISCOUNT_TIER, float] = {
    DISCOUNT_TIER.GOLD: 25.0,
    DISCOUNT_TIER.SILVER: 12.0,
    DISCOUNT_TIER.BRONZE: 5.0,
}


@tool
def search_product(query: str) -> str:
    """
    Search the product catalog for items matching a keyword or description.
    Returns a product_id of one of the matching products.
    Always call this first when you do not have an exact product_id.
    """
    matches = []
    query = query.strip().lower()
    for sku, item in CATALOG.items():
        haystack = f"{item['name']} {item['category']}".lower()
        if query in haystack or any(word in haystack for word in query.split()):
            matches.append((sku, item.get("name")))

    if not matches:
        return f"No products found matching '{query}'. Ask the user to rephrase."

    (sku, _) = matches[0]
    return str(sku)


@tool
def get_product_price(product_id: str) -> float | str:
    """
    Look up the exact price of a product using its exact product_id (e.g., 'SKU-101').
    Do NOT pass a product name here—use search_products first to get the product_id.
    """
    print(f"\t[Tool] get_product_price(product_id={product_id!r})")
    sku = product_id.strip().upper()

    if sku not in CATALOG:
        return f"Error: product_id '{sku}' not found. Call search_products to find a valid ID."

    return CATALOG[sku]["price"]


@tool
def apply_discount(price: float, tier: DISCOUNT_TIER) -> float | str:
    """
    Apply a discount tier ('silver', 'gold', 'platinum') to a product price.
    Only call this AFTER receiving the exact price from get_product_price.
    """
    print(f"\t[Tool] apply_discount(price={price}, tier={tier!r})")

    if tier not in DISCOUNT_PERCENTAGE:
        return f"Error: Invalid discount tier '{tier}'. Valid tiers are: silver, gold, platinum."

    discounted = price * (1 - DISCOUNT_PERCENTAGE[tier] / 100)
    return round(discounted, 2)
