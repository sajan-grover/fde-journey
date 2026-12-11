order_items = [
    {"name": "Custom Theme Setup", "price": 120, "qty": 1},
    {"name": "Speed Optimization", "price": 45, "qty": 2},
    {"name": "Contact Form Addon", "price": 25, "qty": 1},
]
subtotal = 0
for item in order_items:
    line_total = item["price"] * item["qty"]
    subtotal = subtotal + line_total
    print(f'{item["name"]} x{item["qty"]} = ${line_total}')
if subtotal >= 200:
    discount = subtotal * 0.10
else:
    discount = 0    
final_total = subtotal - discount
print("---")
print(f"Subtotal: ${subtotal}")
print(f"Discount: -${discount}")
print(f"Final Total: ${final_total}")    