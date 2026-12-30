# Silvermoon 777 Bar and Lounge
# Food ordering and billing program
MENU = {
    "Soup": [
        ("Veg Clear Soup", 70), ("Chicken Clear Soup", 80),
        ("Vegetable Sweet Corn Soup", 100), ("Chicken Sweet Corn Soup", 120),
        ("Veg Hot & Sour Soup", 100), ("Chicken Hot & Sour Soup", 120),
        ("Veg Manchow Soup", 120), ("Chicken Manchow Soup", 140),
    ],
    "Salads": [
        ("Green Salad", 100), ("Onion Salad", 100), ("Egg Salad", 150),
        ("Chicken Salad", 220), ("Prawn Salad", 250),
    ],
    "Vegetarian Appetizers": [
        ("Roasted Papad", 20), ("Fried Papad", 20), ("Masala Papad", 40),
        ("Masala Peanut", 100), ("Chat Pata Aloo", 120), ("Boiled Green Peas", 120),
        ("French Fries", 150), ("Veg Fingers", 150), ("Chilli Garlic Pops", 150),
        ("Tandoori Aloo", 150), ("Paneer Pakora", 200), ("Cheese Cherry Pineapple", 200),
        ("Chilli Paneer", 250), ("Red Pepper Paneer (Dry)", 250),
        ("Mushroom Salt and Pepper", 250), ("Corn Masala", 250),
        ("Corn Salt and Pepper", 250), ("Veg Manchurian", 250),
        ("Crispy Chilli Babycorn", 250), ("Paneer Tikka", 300),
    ],
    "Non-Vegetarian Appetizers": [
        ("Boiled Egg (2)", 100), ("Prawn Papad", 100), ("Omelette (2)", 120),
        ("Scrambled Egg (2)", 120), ("Egg Pakora (2)", 150), ("Katla Fry (1)", 180),
        ("Pomfret Fry (1)", 350), ("Pomfret Tandoor (1)", 380),
        ("Fish Fry (3)", 350), ("Fish Fry (6)", 600),
        ("Fish Finger (3)", 350), ("Fish Finger (6)", 600),
        ("Shrimp Salt and Pepper", 300), ("Fish Punjabi (3)", 300), ("Fish Punjabi (6)", 600),
        ("Garlic Prawn (4)", 350), ("Schezwan Prawn (4)", 350), ("Chilli Prawn (4)", 350),
        ("Golden Fried Prawn (6)", 500), ("Garlic Fish (6)", 500),
        ("Schezwan Fish (6)", 500), ("Chilli Fish (6)", 500),
        ("Fish in Butter Garlic Sauce (6)", 550), ("Fish Tikka (4)", 600),
        ("Fish Irani (4)", 600), ("Fish Afghani (4)", 600),
        ("Chicken Pakora (6)", 300), ("Boiled Veg with Chicken", 350),
        ("Chilli Chicken (6)", 350), ("Garlic Chicken (6)", 350), ("Pan Fried Chicken (6)", 350),
    ],
    "Pulao, Biryani & Noodles": [
        ("Steamed Rice", 130), ("Jeera Pulao / Jeera Rice", 180), ("Vegetable Pulao", 220),
        ("Vegetable Fried Rice", 200), ("Egg Fried Rice", 220),
        ("Chicken Fried Rice", 280), ("Mixed Fried Rice", 330),
        ("Burnt Garlic Rice (Veg)", 230), ("Burnt Garlic Rice (Chicken, Mix)", 350),
        ("Vegetable Noodles", 180), ("Egg Noodles", 200),
        ("Chicken Noodles", 240), ("Mixed Noodles", 280),
        ("Chilli Garlic Noodles (Veg)", 240), ("Chilli Garlic Noodles (Chicken)", 300),
        ("Pan Fried Gravy Chicken", 300), ("Mix Noodles", 350),
        ("Chicken Biryani (Raita)", 350), ("Mutton Biryani (Raita)", 450),
        ("777 Special Biryani (2 chicken, 2 egg, 2 aloo, 2 mutton)", 777),
    ],
    "Desserts": [
        ("Chocolate Ice Cream", 40), ("Butterscotch Ice Cream", 40),
        ("Vanilla Ice Cream", 40), ("Plain Dahi", 80), ("Mix Raita", 100),
        ("Pineapple Raita", 100), ("Fried Ice Cream", 150), ("Sizzling Brownie", 250),
    ],
    "Beverages": [
        ("Soda", 40), ("Mineral Water (Bisleri)", 40), ("Soft Drinks", 70),
        ("Fresh Lime Soda", 90), ("Masala Soft Drinks", 90), ("Red Bull", 220),
    ],
    "Tandoori Breads": [
        ("Roti (Plain)", 40), ("Roti (Butter)", 45), ("Naan (Plain)", 45),
        ("Naan (Butter)", 50), ("Masala Kulcha", 60), ("Garlic Naan", 70),
        ("Lachha Paratha", 70), ("Methi Paratha", 70),
    ],
    "Vegetarian Main Course": [
        ("Yellow Dal Butter Fry", 200), ("Dal Makhani", 230), ("Veg Lababdar", 280),
        ("Veg Kolhapuri", 280), ("Sabji Jaipuri", 280), ("Punjabi Aloo Dum", 280),
        ("Chilly Paneer", 300), ("Veg Manchurian", 300), ("Mushroom Masala", 300),
        ("Aloo Gobi Matar", 300), ("Paneer Do Pyaza", 350), ("Hare Matar Paneer", 350),
        ("Paneer Lababdar", 350), ("Paneer Butter Masala", 350), ("Paneer Kadai", 350),
        ("Veg Navratan Korma", 350),
    ],
    "Non-Vegetarian Main Course": [
        ("Katla Kaliya (1 pc)", 220), ("Katla Kaliya (2 pcs)", 350),
        ("Pomfret Masala (1 pc)", 450), ("Bhetki Fish in Tomato Curry (4 pcs)", 650),
        ("Ajwaini Fish (4 pcs)", 650), ("Methi Fish Bhetki (4 pcs)", 650),
        ("Chilli Fish Bhetki (6 pcs)", 550), ("Garlic Fish Bhetki (6 pcs)", 550),
        ("Prawn in Coriander Sauce (6 pcs)", 550), ("Prawn Malai Curry (6 pcs)", 600),
        ("Prawn Masala (6 pcs)", 600), ("Chicken Kosha", 350),
        ("Chilli Chicken (6 pcs)", 380), ("Garlic Chicken (6 pcs)", 380),
        ("Shanghai Chicken", 400), ("Schezwan Chicken", 400), ("Hunan Chicken", 400),
        ("Lemon Chicken", 400), ("Kung Pao Chicken", 400), ("Chicken Bharta", 450),
        ("Afghani Bhartha", 450), ("Chicken Tikka Masala", 500), ("Chicken Reshmi Masala", 500),
        ("Chicken Butter Masala", 500), ("Chicken Do Pyaza", 500),
        ("Lababdar Chicken", 550), ("Dak Bungalow Chicken", 550), ("Dhania Patta Chicken", 550),
        ("Clay Pot Smokey Chicken", 550), ("Mutton Liver Masala", 500),
        ("Mutton Kosha (4 pcs)", 650), ("Sohini Mutton (4 pcs)", 700),
        ("Mutton Handi (4 pcs)", 700), ("Mutton Rogan Juice (4 pcs)", 700),
    ],
    "Sizzlers": [
        ("Vegetable Oriental Style Sizzler", 399), ("Assorted Chicken Sizzler", 499),
        ("777 Signature Sizzler", 599),
        ("Chilli Garlic Pepper Chicken (6)", 350), ("Konjee Crispy Chicken", 350),
        ("Honey Garlic Chicken", 400), ("Kung Pao Chicken (6)", 400),
        ("Chicken Hot Basil (6)", 400), ("Drums of Heaven (4)", 400),
        ("Chicken Tikka (6)", 450), ("Chicken Reshmi (6)", 450),
        ("Chicken Chakori Kabab (6)", 500), ("Chicken Malai Kabab (6)", 500),
        ("Chicken Tangri (2)", 280), ("Chicken Tangri (4)", 480),
        ("Tandoori Chicken (Half)", 280), ("Tandoori Chicken (Full)", 480),
        ("Mutton Bhuna", 550), ("Mutton Adraki Kabab (4)", 600),
        ("Mutton Galouti Kabab (4)", 550), ("Dry Mutton (4)", 650),
    ],
    "777 Signature Appetizers": [
        ("Dry Mushroom + Fries + Baby Corn + Paneer Tikka", 777),
        ("Fish Fry (2) + Chilli Fish (2) + Chilli Prawn (2) + Fries", 777),
        ("Chilli Chicken (3) + Chicken Tikka (2) + Chicken Tangri (2)", 777),
        ("Mutton Bhuna + Mutton Galouti (2) + Masala Kulcha (1)", 777),
    ],
}


# Store ordered items as [name, price, quantity]
order = []


def get_number(message, low, high):
    while True:
        answer = input(message)
        if answer.isdigit():
            number = int(answer)
            if number >= low and number <= high:
                return number
        print("Please enter a number from", low, "to", high)


def place_order():
    sections = []
    number = 1
    for section in MENU:
        sections.append(section)
        print(number, ".", section)
        number = number + 1
    print("0. Back")

    choice = get_number("Choose section: ", 0, number - 1)
    if choice == 0:
        return

    section = sections[choice - 1]
    items = MENU[section]

    while True:
        print("\n", section)
        number = 1
        for item in items:
            print(number, ".", item[0], "- Rs.", item[1])
            number = number + 1
        print("0. Back to main menu")
        choice = get_number("Choose item: ", 0, number - 1)
        if choice == 0:
            break

        quantity = get_number("Enter quantity: ", 1, 999)
        name = items[choice - 1][0]
        price = items[choice - 1][1]
        found = False
        for ordered_item in order:
            if ordered_item[0] == name and ordered_item[1] == price:
                ordered_item[2] = ordered_item[2] + quantity
                found = True
                break
        if found == False:
            order.append([name, price, quantity])
        print("Item added to order.")


def edit_order():
    if len(order) == 0:
        print("Order is empty.")
        return

    number = 1
    for item in order:
        print(number, ".", item[0], "Quantity:", item[2])
        number = number + 1
    print("0. Back")
    choice = get_number("Choose item to edit: ", 0, number - 1)
    if choice == 0:
        return
    quantity = get_number("New quantity (0 to remove): ", 0, 999)
    if quantity == 0:
        del order[choice - 1]
    else:
        order[choice - 1][2] = quantity
    print("Order updated.")


def calculate_bill(discount_percent):
    subtotal = 0
    for item in order:
        subtotal = subtotal + item[1] * item[2]
    discount = round(subtotal * discount_percent / 100, 2)
    gst = round((subtotal - discount) * 5 / 100, 2)
    total = round(subtotal - discount + gst, 2)
    return subtotal, discount, gst, total


def show_bill(discount_percent):
    if len(order) == 0:
        print("Order is empty.")
        return

    subtotal, discount, gst, total = calculate_bill(discount_percent)
    print("\nSILVERMOON 777 BAR AND LOUNGE")
    print("------------------------------")
    for item in order:
        amount = item[1] * item[2]
        print(item[0], "x", item[2], "- Rs.", format(amount, ".2f"))
    print("------------------------------")
    print("Subtotal: Rs.", format(subtotal, ".2f"))
    print("Discount:", discount_percent, "% - Rs.", format(discount, ".2f"))
    print("GST: 5% - Rs.", format(gst, ".2f"))
    print("Total: Rs.", format(total, ".2f"))


def checkout():
    if len(order) == 0:
        print("Order is empty.")
        return

    discount_percent = get_number("Discount percent (0 if none): ", 0, 100)
    show_bill(discount_percent)
    subtotal, discount, gst, total = calculate_bill(discount_percent)
    print("1. Cash")
    print("2. Other payment")
    print("0. Cancel")
    payment = get_number("Payment method: ", 0, 2)
    if payment == 0:
        return

    change = 0
    cash = 0
    if payment == 1:
        while True:
            try:
                cash = float(input("Cash received: "))
                if cash >= total and cash < 1000000000:
                    break
            except ValueError:
                pass
            print("Enter a valid amount covering the total.")
        change = round(cash - total, 2)
        print("Change: Rs.", format(change, ".2f"))

    confirm = input("Confirm payment and save bill? (Y/N): ").lower()
    if confirm != "y" and confirm != "yes":
        print("Checkout cancelled.")
        return

    # Append each completed bill to a text file.
    try:
        file = open("bills.txt", "a", encoding="utf-8")
        file.write("\nSILVERMOON 777 BAR AND LOUNGE\n")
        file.write("------------------------------\n")
        for item in order:
            amount = item[1] * item[2]
            file.write(item[0] + " x " + str(item[2]) + " - Rs. " + format(amount, ".2f") + "\n")
        file.write("Subtotal: Rs. " + format(subtotal, ".2f") + "\n")
        file.write("Discount: Rs. " + format(discount, ".2f") + "\n")
        file.write("GST 5%: Rs. " + format(gst, ".2f") + "\n")
        file.write("Total: Rs. " + format(total, ".2f") + "\n")
        if payment == 1:
            file.write("Cash received: Rs. " + format(cash, ".2f") + "\n")
            file.write("Change: Rs. " + format(change, ".2f") + "\n")
        else:
            file.write("Payment: Other\n")
        file.write("------------------------------\n")
        file.close()
    except OSError:
        print("Could not save bill. Order is still available.")
        return

    print("Bill saved to bills.txt. Thank you!")
    del order[:]


def main():
    print("Welcome to Silvermoon 777 Bar and Lounge")
    while True:
        print("\n1. Place order")
        print("2. View bill")
        print("3. Edit order")
        print("4. Checkout")
        print("0. Exit")
        choice = get_number("Choose option: ", 0, 4)
        if choice == 1:
            place_order()
        elif choice == 2:
            show_bill(0)
        elif choice == 3:
            edit_order()
        elif choice == 4:
            checkout()
        elif choice == 0:
            if len(order) > 0:
                answer = input("Discard unpaid order? (Y/N): ").lower()
                if answer != "y" and answer != "yes":
                    continue
            print("Thank you!")
            break


if __name__ == "__main__":
    main()

