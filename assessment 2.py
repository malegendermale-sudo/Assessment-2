items = {
    "A1": {"name": "Water", "price": 1.50},
    "A2": {"name": "Coca cola", "price": 1.00},
    "A3": {"name": "pepsi", "price": 0.75},
    "B1": {"name": "Lay's", "price": 0.50},
    "B2": {"name": "Cheetos", "price": 1.25},
    "B3": {"name": "Cheetos", "price": 4.50},
    "C1": {"name": "Mars", "price": 4.00},
    "C2": {"name": "Reese's", "price": 2.00},
    "C3": {"name": "Twix", "price": 5.00}
}

def display_items():
    print("\nItems Available:")
    for code, item in items.items():
        print(f"{code}: {item['name']} - AED{item['price']:.2f}")

def vending_machine():
    balance = float(input("Insert money (AED): "))
    while True:
        display_items()
        choice = input("Enter item code (or 'exit' to quit): ").upper()

        if choice == "EXIT":
            print(f"Returning change: AED{balance:.2f}")
            break

        if choice not in items:
            print("Invalid code. Please try again.\n")
            continue

        item = items[choice]
        price = item["price"]

        if balance >= price:
            balance -= price
            print(f"Dispensing {item['name']}. Remaining balance: AED{balance:.2f}\n")
        else:
            print(f"Not enough balance for {item['name']}. It costs AED{price:.2f}.\n")

# Run the vending machine
vending_machine()