import datetime

# ---------------------- Constants ----------------------
MENU = {
    1: ("Baked chicken", 30.00),
    2: ("Smoked salmon", 20.85),
    3: ("Grilled steak", 25.50),
    4: ("Veggie burger", 12.99),
    5: ("Pasta Alfredo", 18.75),
    6: ("Tandoori paneer", 16.60)
}
TAX_RATE = 0.13
DISCOUNT_RATE = 0.10
TIP_OPTIONS = {1: 0.10, 2: 0.15, 3: 0.20}

# ---------------------- Input Validation ----------------------
def get_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")

def get_postal_code():
    while True:
        code = input("Enter your postal code (7 characters): ").strip()
        if len(code) == 7:
            return code
        print("Postal code must be 7 characters.")

def get_confirmation(prompt):
    while True:
        value = input(prompt).strip().lower()
        if value in ['y', 'n']:
            return value
        print("Please enter 'y' or 'n'.")

def get_valid_int(prompt, valid_range):
    while True:
        try:
            value = int(input(prompt))
            if value in valid_range:
                return value
            print(f"Enter a valid option: {valid_range}")
        except ValueError:
            print("Enter a valid number.")

def get_positive_int(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value > 0:
                return value
            print("Quantity must be positive.")
        except ValueError:
            print("Enter a valid number.")

# ---------------------- Menu Display ----------------------
def show_menu():
    print("\nMenu:")
    for key, (name, price) in MENU.items():
        print(f"{key}. {name} - ${price:.2f}")

# ---------------------- Receipt Formatting ----------------------
def format_receipt_line(name, qty, price):
    total = qty * price
    return f"{name:<25}{qty:>4}            ${price:>6.2f}        ${total:>6.2f}"

# ---------------------- Main Program ----------------------
def main():
    print("Welcome to the Meal Ordering System!\n")

    # Customer Info
    fname = get_non_empty("Enter your first name: ")
    lname = get_non_empty("Enter your last name: ")
    address = get_non_empty("Enter your full delivery address: ")
    city = get_non_empty("Enter your city: ")
    province = get_non_empty("Enter your province: ")
    postal_code = get_postal_code()
    instructions = input("Enter any special instructions: ")
    phone = get_non_empty("Enter your phone number: ")

    # Order taking
    order_items = []
    while True:
        show_menu()
        item_no = get_valid_int("Choose an item number: ", MENU.keys())
        quantity = get_positive_int(f"Enter quantity for {MENU[item_no][0]}: ")
        order_items.append({
            'name': MENU[item_no][0],
            'price': MENU[item_no][1],
            'quantity': quantity
        })
        if get_confirmation("Do you want to add more? (y/n): ") == 'n':
            break

    # Tip
    print("\nTip Options:\n1. 10%\n2. 15%\n3. 20%")
    tip_choice = get_valid_int("Choose tip option (1-3): ", TIP_OPTIONS.keys())
    tip_rate = TIP_OPTIONS[tip_choice]

    # Calculations
    subtotal = sum(item['price'] * item['quantity'] for item in order_items)
    discount = subtotal * DISCOUNT_RATE
    tax = (subtotal - discount) * TAX_RATE
    tip = (subtotal - discount) * tip_rate
    total = subtotal - discount + tax + tip

    # Receipt
    receipt_lines = [
        "----------------------------Receipt-----------------------------",
        f"{fname} {lname}",
        f"{address}",
        f"{city},{province}, {postal_code}",
        f"{instructions}",
        "",
        "Order                   Item Amt        Item Price         Total",
        "--------------------    --------        ----------      --------"
    ]

    for item in order_items:
        line = format_receipt_line(item['name'], item['quantity'], item['price'])
        receipt_lines.append(line)

    receipt_lines += [
        f"\n{'10% student savings':<50} -${discount:.2f}",
        f"{'Sub Total':>55} ${subtotal - discount:.2f}",
        f"{'Delivery (Weived)':>55} $0.00",
        f"{'Tips ({:.0f}%)'.format(tip_rate*100):>55} ${tip:.2f}",
        f"{'Tax (13%)':>55} ${tax:.2f}",
        f"{'':>55} --------",
        f"{'TOTAL':>55} ${total:.2f}",
        ""
    ]

    receipt_text = "\n".join(receipt_lines)

    # Output to screen and file
    print("\n" + receipt_text)
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"receipt_{fname.lower()}_{timestamp}.txt"
    with open(filename, 'w') as f:
        f.write(receipt_text)

    print(f"Receipt saved to {filename}")

if __name__ == "__main__":
    main()
