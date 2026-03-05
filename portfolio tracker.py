# hardcoded stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "AMZN": 200
}

total_investment = 0

print("Stock Portfolio Tracker")

for i in range(3):
    name = input("Enter stock name (AAPL, TSLA, GOOG, AMZN): ")
    quantity = int(input("Enter quantity: "))
    
    if name in stocks:
        price = stocks[name]
        value = price * quantity
        total_investment += value
        print("Value of", name, "=", value)
    else:
        print("Stock not found")

print("Total Investment Value =", total_investment)