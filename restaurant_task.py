ADMIN_PASSWORD = "1234"

menu = {
    "Food": {
        "Burger": 50,
        "Pizza": 100,
        "Pasta": 80
    },
    "Drinks": {
        "Coke": 15,
        "Juice": 20,
        "Tea": 10
    }
}

offers = {
    "Pizza": 10,
    "Juice": 5
}

inventory = {
    "Burger": 10,
    "Pizza": 8,
    "Pasta": 12,
    "Coke": 20,
    "Juice": 15,
    "Tea": 30
}

LOW_STOCK = 5
reservations = []
staff = []
feedback_list = []

def show_menu():
    print("\n--- Menu ---")
    for category in menu:
        print(f"\n{category}:")
        for item in menu[category]:
            price = menu[category][item]
            if item in offers:
                offer = f" (-{offers[item]}%)"
            else:
                offer = ""
            print(f"  {item}: {price} EGP{offer}")

def apply_discount(item, price):
    if item in offers:
        return price * (1 - offers[item] / 100)
    return price

def take_order():
    order = {}
    show_menu()
    while True:
        item = input("\nEnter item name (or 'done'): ").title()
        if item.lower() == "done":
            break
        found = False
        for category in menu:
            if item in menu[category]:
                found = True
                break
        if found:
            if item in inventory:
                if inventory[item] == 0:
                    print("Sorry, item out of stock.")
                    continue
            else:
                print("Item not found in inventory.")
                continue

            qty = input(f"Quantity of {item} (Available: {inventory[item]}): ")
            if qty.isdigit():
                qty = int(qty)
                if qty <= inventory[item]:
                    if item in order:
                        order[item] += qty
                    else:
                        order[item] = qty
                else:
                    print("Not enough stock available.")
            else:
                print("Invalid quantity.")
        else:
            print("Item not on menu.")
    return order


def update_inventory(order):
    for item in order:
        qty = order[item]
        if item in inventory:
            inventory[item] -= qty
            if inventory[item] <= LOW_STOCK:
                print(f"Low stock warning: {item} ({inventory[item]} left)")

def choose_order_type():
    print("\nOrder type:")
    print("1. Dine-in")
    print("2. Take Away")
    print("3. Delivery")
    choice = input("Choose option (1/2/3): ")
    if choice == "3":
        name = input("Enter your name: ")
        phone = input("Phone number: ")
        address = input("Delivery address: ")
        return "Delivery", {"name": name, "phone": phone, "address": address}
    elif choice == "2":
        return "Take Away", None
    else:
        return "Dine-in", None

def calculate_total(order):
    subtotal = 0
    for item in order:
        qty = order[item]
        price = None
        for category in menu:
            if item in menu[category]:
                price = apply_discount(item, menu[category][item])
        if price is not None:
            subtotal += price * qty
    tax = subtotal * 0.14
    total = subtotal + tax
    return subtotal, tax, total


def print_receipt(order, subtotal, tax, total, order_type, delivery_info=None):
    print("\n--- Receipt ---")
    for item in order:
        qty = order[item]
        for category in menu:
            if item in menu[category]:
                unit_price = apply_discount(item, menu[category][item])
                print(f"{item} x{qty} = {unit_price * qty:.2f} EGP")
    print(f"\nSubtotal: {subtotal:.2f} EGP")
    print(f"Tax (14%): {tax:.2f} EGP")
    print(f"Total: {total:.2f} EGP")
    print(f"Order Type: {order_type}")
    if delivery_info:
        print(f"Deliver to: {delivery_info['name']}, {delivery_info['phone']}, {delivery_info['address']}")
    print("Thank you for your order!")


def make_reservation():
    print("\n--- Table Reservation ---")
    name = input("Name: ")
    guests = input("Number of guests: ")
    time = input("Time (e.g. 7:30 PM): ")
    reservations.append({"name": name, "guests": guests, "time": time})
    print("Reservation confirmed!")


def restock_inventory():
    item = input("Enter item to restock: ").title()
    qty = input("Enter quantity to add: ")
    if item in inventory and qty.isdigit():
        inventory[item] += int(qty)
        print(f"{item} stock updated to {inventory[item]}")
    else:
        print("Invalid item or quantity.")


def manage_staff():
    while True:
        print("\n--- Staff Management ---")
        print("1. Add Staff")
        print("2. Remove Staff")
        print("3. View Staff")
        print("4. Back")
        choice = input("Choose: ")

        if choice == "1":
            add_staff()
        elif choice == "2":
            remove_staff()
        elif choice == "3":
            view_staff()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

def add_staff():
    sid = input("Enter staff ID (e.g. ST001): ").strip()
    name = input("Enter staff name: ").strip()
    role = input("Enter role (e.g. Chef, Waiter, Cashier): ").strip()
    staff.append({"id": sid, "name": name, "role": role})
    print("Staff added.")

def remove_staff():
    sid = input("Enter staff ID to remove: ").strip()
    for i, s in enumerate(staff):
        if s["id"] == sid:
            staff.pop(i)
            print("🗑️ Staff removed.")
            return
    print("Staff not found.")

def view_staff():
    if not staff:
        print("No staff added.")
        return
    print("\n--- Staff List ---")
    for s in staff:
        print(f"{s['id']}: {s['name']} ({s['role']})")

def collect_feedback():
    print("\n--- Customer Feedback ---")
    name = input("Enter your name (optional): ").strip()
    comment = input("Please leave your feedback: ").strip()
    rating_input = input("Rate us from 1 to 5 (optional): ").strip()

    if rating_input.isdigit():
        rating = int(rating_input)
        if rating < 1 or rating > 5:
            print("Invalid rating. Ignored.")
            rating = None
    else:
        if rating_input != "":
            print("Invalid rating format. Ignored.")
        rating = None

    feedback = {
        "name": name if name else "Anonymous",
        "comment": comment,
        "rating": rating
    }
    feedback_list.append(feedback)
    print("Thank you for your feedback!")

def view_feedback():
    print("\n--- All Customer Feedback ---")
    if not feedback_list:
        print("No feedback yet.")
        return
    for fb in feedback_list:
        print(f"\nFrom: {fb['name']}")
        print(f"Rating: {fb['rating'] if fb['rating'] else 'No rating'}")
        print(f"Comment: {fb['comment']}")

def customer_menu():
    while True:
        print("\n--- Customer Menu ---")
        print("1. Place Order")
        print("2. Reserve Table")
        print("3. Leave Feedback")
        print("4. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            order_type, delivery_info = choose_order_type()
            order = take_order()
            if not order:
                print("No items ordered.")
                continue
            subtotal, tax, total = calculate_total(order)
            update_inventory(order)
            print_receipt(order, subtotal, tax, total, order_type, delivery_info)

        elif choice == "2":
            make_reservation()

        elif choice == "3":
            collect_feedback()

        elif choice == "4":
            break
        else:
            print("Invalid choice.")

def admin_menu():
    pwd = input("Enter admin password: ")
    if pwd != ADMIN_PASSWORD:
        print("Incorrect password.")
        return

    while True:
        print("\n--- Admin Menu ---")
        print("1. Restock Inventory")
        print("2. Staff Management")
        print("3. View Customer Feedback")
        print("4. Back to Main Menu")
        choice = input("Enter your choice: ")

        if choice == "1":
            restock_inventory()
        elif choice == "2":
            manage_staff()
        elif choice == "3":
            view_feedback()
        elif choice == "4":
            break
        else:
            print("Invalid choice.")

def main_menu():
    while True:
        print("\n========== Python Restaurant ==========")
        print("1. Customer Menu")
        print("2. Admin Menu")
        print("3. Exit")
        choice = input("Choose option: ")

        if choice == "1":
            customer_menu()
        elif choice == "2":
            admin_menu()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

main_menu()
