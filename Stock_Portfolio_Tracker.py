# ============================================
#   TASK 2: Stock Portfolio Tracker
# ============================================

# Hardcoded stock prices dictionary
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 185,
    "META": 510,
    "NVDA": 875,
    "NFLX": 620
}

print("==============================")
print("   STOCK PORTFOLIO TRACKER   ")
print("==============================")
print("Available Stocks:", list(stock_prices.keys()))
print()

portfolio = {}
total_investment = 0

# User input loop
while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print(f"  ❌ '{stock}' not found. Try again.")
        continue

    quantity = int(input(f"  Enter quantity for {stock}: "))
    portfolio[stock] = quantity

# Calculate and display total investment
print("\n==============================")
print("       YOUR PORTFOLIO        ")
print("==============================")

for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = price * qty
    total_investment += value
    print(f"  {stock:<8} x{qty:<5} @ ${price:<6} = ${value}")

print("------------------------------")
print(f"  TOTAL INVESTMENT  = ${total_investment}")
print("==============================")

# Optional: Save to file
save = input("\nSave result? (txt / csv / no): ").lower()

if save == "txt":
    with open("portfolio.txt", "w") as f:
        f.write("=== MY STOCK PORTFOLIO ===\n\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            f.write(f"{stock:<8} x{qty}  @ ${price}  = ${value}\n")
        f.write(f"\nTOTAL INVESTMENT: ${total_investment}\n")
    print("✅ Saved as portfolio.txt")

elif save == "csv":
    with open("portfolio.csv", "w") as f:
        f.write("Symbol,Quantity,Price,Total Value\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = price * qty
            f.write(f"{stock},{qty},{price},{value}\n")
        f.write(f",,TOTAL,{total_investment}\n")
    print("✅ Saved as portfolio.csv")

else:
    print("No file saved. Goodbye!")
