owner1 = "Vignesh"
discount1 = 10

cart1 = []

cart1.append({"name": "Laptop", "price": 50000, "qty": 1})
cart1.append({"name": "Mouse", "price": 1000, "qty": 2})
cart1.append({"name": "Keyboard", "price": 1500, "qty": 1})

owner2 = "Rahul"
discount2 = 5

cart2 = []

cart2.append({"name": "Book", "price": 500, "qty": 3})
cart2.append({"name": "Pen", "price": 20, "qty": 5})
cart2.append({"name": "Notebook", "price": 100, "qty": 4})

print("Customer 1 Cart")
total1 = 0

for item in cart1:
    print(item["name"], item["price"], item["qty"])
    total1 += item["price"] * item["qty"]

final1 = total1 - (total1 * discount1 / 100)

print("Total =", total1)
print("Discount =", discount1, "%")
print("Final Total =", final1)

print("\nCustomer 2 Cart")
total2 = 0

for item in cart2:
    print(item["name"], item["price"], item["qty"])
    total2 += item["price"] * item["qty"]

final2 = total2 - (total2 * discount2 / 100)

print("Total =", total2)
print("Discount =", discount2, "%")
print("Final Total =", final2)

price_tuple = (1000,)

print("\nTuple:", price_tuple)
print("Tuples are immutable and cannot be modified.")

print("\nMutable Data Types:")
print("List, Dictionary, Set")

print("\nImmutable Data Types:")
print("Tuple, String, Integer")