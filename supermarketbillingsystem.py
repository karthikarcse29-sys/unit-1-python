items = []
prices = []
quantities = []

def display_cart():
    print("\n--- Shopping Cart ---")
    total = 0
    for i in range(len(items)):   
        cost = prices[i] * quantities[i]
        print(items[i], "- Price:", prices[i], "Qty:", quantities[i], "Cost:", cost)
        total += cost
    print("Total Bill = Rs.", total)

while True:   
    print("\n===== SUPERMARKET SYSTEM =====")
    print("1. Add Item")
    print("2. Display Cart")
    print("3. Remove Item")
    print("4. Checkout and Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        name = input("Enter item name: ")
        price = int(input("Enter item price: "))
        qty = int(input("Enter quantity: "))

        items.append(name)
        prices.append(price)
        quantities.append(qty)
        print("Item added successfully!")

    elif choice == 2:
        display_cart()

    elif choice == 3:
        name = input("Enter item name to remove: ")
        found = False

        for i in range(len(items)):   
            if items[i] == name:
                items.pop(i)
                prices.pop(i)
                quantities.pop(i)
                print("Item removed!")
                found = True
                break   

        if not found:
            print("Item not found!")

    elif choice == 4:
        print("\nFinal Bill:")
        display_cart()
        print("Thank you for shopping!")
        break   

    else:
        print("Invalid choice!")
        continue   


