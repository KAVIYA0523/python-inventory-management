import json
import os

FILE = "inventory.json"

class InventorySystem:
    def __init__(self):
        self.products = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(FILE):
            with open(FILE, "r") as f:
                self.products = json.load(f)

    def save_data(self):
        with open(FILE, "w") as f:
            json.dump(self.products, f, indent=4)

    def add_product(self):
        name = input("Enter product name: ")
        if name in self.products:
            print("Already exists!")
            return

        try:
            qty = int(input("Enter quantity: "))
            price = float(input("Enter price: "))
        except:
            print("Invalid input!")
            return

        self.products[name] = {"qty": qty, "price": price}
        self.save_data()
        print("Added!")

    def update_product(self):
        name = input("Enter product name: ")
        if name not in self.products:
            print("Not found!")
            return

        qty = int(input("New quantity: "))
        price = float(input("New price: "))

        self.products[name] = {"qty": qty, "price": price}
        self.save_data()
        print("Updated!")

    def sell_product(self):
        name = input("Enter product name: ")
        if name not in self.products:
            print("Not found!")
            return

        qty = int(input("Quantity to sell: "))
        if qty > self.products[name]["qty"]:
            print("Not enough stock!")
            return

        self.products[name]["qty"] -= qty
        self.save_data()
        print("Sold!")

    def view_stock(self):
        for name, data in self.products.items():
            print(name, data)

    def menu(self):
        while True:
            print("\n1.Add 2.Update 3.Sell 4.View 5.Exit")
            ch = input("Choose: ")

            if ch == "1":
                self.add_product()
            elif ch == "2":
                self.update_product()
            elif ch == "3":
                self.sell_product()
            elif ch == "4":
                self.view_stock()
            elif ch == "5":
                break
            else:
                print("Invalid!")

if __name__ == "__main__":
    obj = InventorySystem()
    obj.menu()