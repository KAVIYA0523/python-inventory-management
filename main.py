products = []

def add_product():
    name = input("Enter product name: ")

    for product in products:
        if product["name"].lower() == name.lower():
            print("Product already exists")
            return

    price = float(input("Enter price: "))
    quantity = int(input("Enter quantity: "))

    product = {
        "name": name,
        "price": price,
        "quantity": quantity
    }

    products.append(product)
    print("Product added successfully")


def update_product():
    name = input("Enter product name to update: ")

    for product in products:
        if product["name"].lower() == name.lower():
            print("1. Update Price")
            print("2. Update Quantity")

            choice = input("Enter choice: ")

            if choice == "1":
                product["price"] = float(input("Enter new price: "))
            elif choice == "2":
                product["quantity"] = int(input("Enter new quantity: "))
            else:
                print("Invalid choice")
                return

            print("Product updated successfully")
            return

    print("Product not found")


def sell_product():
    name = input("Enter product name to sell: ")

    for product in products:
        if product["name"].lower() == name.lower():

            qty = int(input("Enter quantity to sell: "))

            if qty > product["quantity"]:
                print("Not enough stock ❌")
            else:
                product["quantity"] -= qty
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


menu()