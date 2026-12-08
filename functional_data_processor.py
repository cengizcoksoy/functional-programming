products = [
    {"name": "Laptop", "price": 999.99, "category": "electronics", "in_stock": True},
    {"name": "Python Book", "price": 39.99, "category": "books", "in_stock": True},
    {"name": "Headphones", "price": 149.99, "category": "electronics", "in_stock": False},
    {"name": "Desk Lamp", "price": 29.99, "category": "home", "in_stock": True},
    {"name": "AI Textbook", "price": 89.99, "category": "books", "in_stock": True},
    {"name": "Monitor", "price": 349.99, "category": "electronics", "in_stock": True},
    {"name": "Notebook", "price": 4.99, "category": "office", "in_stock": True},
    {"name": "Keyboard", "price": 79.99, "category": "electronics", "in_stock": False},
]

# Task 1 - Get all in-stock products
in_stock = list(filter(lambda p: p["in_stock"], products))
print("In-stock products:", in_stock)

# Task 2 - Apply a 10% discount
discounted = list(map(
    lambda p: {**p, "discounted_price": round(p["price"] * 0.90, 2)},
    products
))
print("Discounted products:", discounted)

# Task 3 - Electronics under $200
affordable_electronics = list(filter(
    lambda p: p["category"] == "electronics" and p["price"] < 200,
    products
))
print("Electronics under $200:", affordable_electronics)

# Task 4 - Sort products by price
sorted_products = sorted(products, key=lambda p: p["price"])
print("Sorted products:", sorted_products)

# Task 5 - Total value of in-stock products
total_value = sum(p["price"] for p in in_stock)
print(f"Total in-stock value: ${total_value:.2f}")

# Task 6 - Group products by category
categories = {p["category"] for p in products}

grouped_products = {
    category: [p for p in products if p["category"] == category]
    for category in categories
}
print("Grouped products:", grouped_products)