orders = []
for i in range(1,6):
    order = input(f"Enter order {i}: ")
    orders.append(order)

print("--- Original Orders ---")
print(orders)
new_orders = input("Enter additional order: ")
orders.append(new_orders)
print(f"Updated orders: {orders}")
priority_order = input("Enter priority order: ")
orders.insert(0, priority_order)
print(f"Updated orders: {orders}")
search_item = input("Search for an Order: ")
item_count = order.count(search_item)
if item_count == 0:
    first_index = orders.index(search_item)
    print(f"Number of occurrences: {item_count}")
    print(f"First Index: {first_index}")
else:
    print("Order not found.")
cancel_item = input("Enter order to cancel: ")
if cancel_item in orders:
    orders.remove(cancel_item)
    print(f"Updated order: {orders}")
    print(f"Last Order Removes: {cancel_item}")
else:
    print(f"{cancel_item} is not in the order list")
print("===== FINAL ORDER REPORT =====")
print(f"Orders: {orders}")
print(f"Total remaining orders; {len(cancel_item)}")