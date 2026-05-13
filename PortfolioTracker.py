stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "AMZN": 130,
    "MSFT": 320
}

total_investment = 0
portfolio = {}

n = int(input("Enter the number of stocks you want to add: "))

for i in range(n):
    stock_name = input("\nEnter stock name: ").upper()

    if stock_name in stock_prices:
        quantity = int(input("Enter quantity: "))

        portfolio[stock_name] = quantity

        investment = stock_prices[stock_name] * quantity

        total_investment += investment

        print(f"Investment in {stock_name}: ${investment}")

    else:
        print("Stock not found in price list!")

print("\n------ PORTFOLIO SUMMARY ------")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    investment = price * quantity

    print(f"{stock} -> Price: ${price}, Quantity: {quantity}, Total: ${investment}")

print("\nTotal Investment Value: $", total_investment)

save = input("\nDo you want to save the report to a file? (yes/no): ").lower()

if save == "yes":
    file = open("portfolio_report.txt", "w")

    file.write("------ STOCK PORTFOLIO REPORT ------\n\n")

    for stock, quantity in portfolio.items():
        price = stock_prices[stock]
        investment = price * quantity

        file.write(f"{stock} -> Price: ${price}, Quantity: {quantity}, Total: ${investment}\n")

    file.write(f"\nTotal Investment Value: ${total_investment}")

    file.close()

    print("Portfolio report saved successfully in 'portfolio_report.txt'")

else:
    print("Report not saved.")
