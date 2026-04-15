import json

products = []

# 🔥 LOAD DATA
def load_data():
    global products
    try:
        with open("inventory.json", "r") as file:
            products = json.load(file)
    except FileNotFoundError:
        products = []

# 🔥 SAVE DATA
def save_data():
    with open("inventory.json", "w") as file:
        json.dump(products, file)


def add_product():
    name = input("Enter product name: ").strip()

    if name == "":
        print("Name cannot be empty")
        return

    for product in products:
        if product["name"].lower() == name.lower():
            print("Product already exists")
            return

    try:
        price = float(input("Enter price: "))
        quantity = int(input("Enter quantity: "))
    except ValueError:
        print("Invalid input (numbers only)")
        return

    product = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    products.append(product)
    save_data()
    print("Product added successfully")


def update_product():
    name = input("Enter product name to update: ")

    for product in products:
        if product["name"].lower() == name.lower():
            print("1. Update Price")
            print("2. Update Quantity")

            choice = input("Enter choice: ")

            try:
                if choice == "1":
                    product["price"] = float(input("Enter new price: "))
                elif choice == "2":
                    product["quantity"] = int(input("Enter new quantity: "))
                else:
                    print("Invalid choice")
                    return
            except ValueError:
                print("Invalid input")
                return

            save_data()
            print("Product updated successfully")
            return

    print("Product not found")


def sell_product():
    name = input("Enter product name to sell: ")

    for product in products:
        if product["name"].lower() == name.lower():
            try:
                qty = int(input("Enter quantity to sell: "))
            except ValueError:
                print("Invalid input")
                return

            if qty > product["quantity"]:
                print("Not enough stock ❌")
            else:
                product["quantity"] -= qty
                save_data()
                print("Product sold successfully ✅")
                print(f"Remaining stock: {product['quantity']}")
            return

    print("Product not found")


def view_products():
    if not products:
        print("No products available")
    else:
        for p in products:
            print(f"Name: {p['name']}, Price: {p['price']}, Quantity: {p['quantity']}")


def menu():
    while True:
        print("\n1. Add Product")
        print("2. Update Product")
        print("3. Sell Product")
        print("4. View Products")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_product()
        elif choice == "2":
            update_product()
        elif choice == "3":
            sell_product()
        elif choice == "4":
            view_products()
        elif choice == "5":
            break
        else:
            print("Invalid choice")


# 🔥 LOAD WHEN PROGRAM STARTS
load_data()

menu()