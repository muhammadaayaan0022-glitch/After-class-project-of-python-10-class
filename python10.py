

customers = int(input("Enter number of customers: "))

grand_total = 0

for customer in range(1, customers + 1):

    print("\nCustomer", customer)

    items = int(input("Enter number of items: "))

    customer_total = 0
    for item in range(1, items + 1):

        print("\nItem", item)

        name = input("Enter item name: ")
        price = float(input("Enter item price: "))

        if price <= 0:
            print("Invalid price! Item skipped.")
            continue

        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Invalid quantity! Item skipped.")
            continue

        total = price * quantity
        customer_total += total

        print("Item:", name)
        print("Total:", total)

    print("\nCustomer", customer, "Bill =", customer_total)

    grand_total += customer_total

print("\n========== GROCERY BILLING REPORT ==========")

for c in range(1, customers + 1):
    for i in range(1, 2):
        print("Customer", c, "processed")

print("Grand Total = Rs.", grand_total)
print("============================================")
