# Mini Inventory Management System
# Python Internship Final Project

import json
import os

FILE_NAME = "inventory.json"

# Load inventory data
def load_data():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

# Save inventory data
def save_data(data):
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)

# Add product
def add_product(inventory):
    pid = input("Enter Product ID: ")
    name = input("Enter Product Name: ")
    quantity = int(input("Enter Quantity: "))
    price = float(input("Enter Price: "))

    product = {
        "ID": pid,
        "Name": name,
        "Quantity": quantity,
        "Price": price
    }

    inventory.append(product)
    save_data(inventory)
    print("✅ Product Added Successfully!\n")

# View products
def view_products(inventory):
    if not inventory:
        print("No products available.\n")
        return

    print("\n------ Inventory List ------")
    for product in inventory:
        print(f"ID: {product['ID']}")
        print(f"Name: {product['Name']}")
        print(f"Quantity: {product['Quantity']}")
        print(f"Price: ₹{product['Price']}")
        print("----------------------------")
    print()

# Search product
def search_product(inventory):
    search_id = input("Enter Product ID to Search: ")

    for product in inventory:
        if product["ID"] == search_id:
            print("\nProduct Found!")
            print(product)
            return

    print("❌ Product Not Found!\n")

# Update product
def update_product(inventory):
    update_id = input("Enter Product ID to Update: ")

    for product in inventory:
        if product["ID"] == update_id:
            product["Name"] = input("Enter New Name: ")
            product["Quantity"] = int(input("Enter New Quantity: "))
            product["Price"] = float(input("Enter New Price: "))

            save_data(inventory)
            print("✅ Product Updated Successfully!\n")
            return

    print("❌ Product Not Found!\n")

# Delete product
def delete_product(inventory):
    delete_id = input("Enter Product ID to Delete: ")

    for product in inventory:
        if product["ID"] == delete_id:
            inventory.remove(product)
            save_data(inventory)
            print("✅ Product Deleted Successfully!\n")
            return

    print("❌ Product Not Found!\n")

# Main menu
def main():
    inventory = load_data()

    while True:
        print("===== MINI INVENTORY MANAGEMENT SYSTEM =====")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Update Product")
        print("5. Delete Product")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_product(inventory)

        elif choice == "2":
            view_products(inventory)

        elif choice == "3":
            search_product(inventory)

        elif choice == "4":
            update_product(inventory)

        elif choice == "5":
            delete_product(inventory)

        elif choice == "6":
            print("Thank You for Using Inventory System!")
            break

        else:
            print("❌ Invalid Choice! Try Again.\n")

# Run program
main()