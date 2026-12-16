import csv
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150,
    "AMZN": 200,
    "MSFT": 400
}

portfolio = {}

while True:
    stock = input("Enter stock name (or done to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not available!")
        continue
    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Enter a positive quantity!")
            continue

        portfolio[stock] = portfolio.get(stock, 0) + quantity

    except ValueError:
        print("Please enter a valid number!")

total = 0
print("\n----- STOCK PORTFOLIO -----")
with open("portfolio.csv", "w", newline="") as file:

    writer = csv.writer(file)

    writer.writerow(["Stock", "Quantity", "Price", "Investment"])

    for stock, quantity in portfolio.items():

        price = stock_prices[stock]

        investment = price * quantity

        total += investment

        print(stock, quantity, price, investment)

        writer.writerow([stock, quantity, price, investment])

    print("\nTotal Investment:", total)
    writer.writerow(["", "", "Total", total])
print("Portfolio saved successfully!")