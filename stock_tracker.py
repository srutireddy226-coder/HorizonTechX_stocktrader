stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "NFLX": 450,
    "AMZN": 160
}

portfolio_total = 0

print("\n=== STOCK PORTFOLIO CALCULATOR ===")

while True:
    stock_name = input("Enter Stock Name (or DONE): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stocks:
        print("Stock unavailable!")
        continue

    qty = int(input("Enter Quantity: "))

    value = stocks[stock_name] * qty
    portfolio_total += value

    print(f"Added Value: ${value}")

print("\nTotal Portfolio Value: $", portfolio_total)

with open("portfolio_report.txt", "w") as file:
    file.write(f"Total Portfolio Value = ${portfolio_total}")

print("Report saved as portfolio_report.txt")