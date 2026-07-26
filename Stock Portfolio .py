# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 150
}

portfolio = {}
total_investment = 0

# Number of stocks to enter
n = int(input("Enter the number of different stocks: "))

# User input
for i in range(n):
    stock = input(f"\nEnter stock {i+1} name (AAPL, TSLA, GOOGL, MSFT, AMZN): ").upper()

    if stock in stock_prices:
        quantity = int(input(f"Enter quantity of {stock}: "))
        portfolio[stock] = quantity
    else:
        print("Stock not available in price list!")

# Calculate total investment
print("\n------ Portfolio Summary ------")
for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_investment += investment
    print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${investment}")

print("--------------------------------")
print(f"Total Investment Value = ${total_investment}")

# Save to a text file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("-----------------------\n")

    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${investment}\n")

    file.write("-----------------------\n")
    file.write(f"Total Investment Value = ${total_investment}")

print("\nPortfolio details saved to 'portfolio.txt'")