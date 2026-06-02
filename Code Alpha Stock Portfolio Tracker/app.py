stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 350
}

total_value = 0

print("=== Stock Portfolio Tracker ===")

while True:
    stock = input("Enter stock name (AAPL, TSLA, GOOG, MSFT) or 'done': ").upper()

    if stock == "DONE":
        break

    if stock not in stocks:
        print("Stock not found!")
        continue

    quantity = int(input("Enter quantity: "))

    value = stocks[stock] * quantity
    total_value += value

    print(f"{stock}: {quantity} shares = ${value}")

print("\nTotal Investment Value = $", total_value)