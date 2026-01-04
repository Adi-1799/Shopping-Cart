items = []
prices = []
total_price = 0

while True:
    item = input("Enter item ('q' to Quit): ")

    if item.lower() == "q":
        break
    items.append(item)
    prices.append(float(input("Enter price of item: $")))

print("----- YOUR CART -----")
# for item in items:
#     print(item)

for i in range(len(items)):
    print(f"{items[i]:<20}  -  ${prices[i]:>8.2f}")

for price in prices:
    total_price += price
print("----------------------")
print(f"Your Total is: ${total_price:.2f}")