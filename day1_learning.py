# Day 1 - Python Basics
# Learning fundamental concepts for algorithmic trading

# --- VARIABLES ---
print("=== VARIABLES ===")
account_balance = 10000
stock_symbol = "AAPL"
shares_owned = 0
is_market_open = True

print(f"Account Balance: ${account_balance}")
print(f"Watching: {stock_symbol}")
print(f"Shares Owned: {shares_owned}")
print(f"Market Open: {is_market_open}")
print()

# --- DATA TYPES ---
print("=== DATA TYPES ===")
# Integer (whole numbers)
quantity = 10
print(f"Quantity (int): {quantity}, Type: {type(quantity)}")

# Float (decimal numbers)
stock_price = 150.75
print(f"Price (float): {stock_price}, Type: {type(stock_price)}")

# String (text)
company_name = "Apple Inc."
print(f"Company (str): {company_name}, Type: {type(company_name)}")

# Boolean (True/False)
should_buy = False
print(f"Should Buy (bool): {should_buy}, Type: {type(should_buy)}")
print()

# --- CALCULATIONS ---
print("=== CALCULATIONS ===")
buy_price = 100
sell_price = 120
shares = 10

profit_per_share = sell_price - buy_price
total_profit = profit_per_share * shares
profit_percentage = (profit_per_share / buy_price) * 100

print(f"Buy Price: ${buy_price}")
print(f"Sell Price: ${sell_price}")
print(f"Shares: {shares}")
print(f"Profit per Share: ${profit_per_share}")
print(f"Total Profit: ${total_profit}")
print(f"Profit Percentage: {profit_percentage}%")
print()

# --- PRACTICE EXERCISES ---
print("=== PRACTICE ===")

# Exercise 1: Calculate portfolio value
exercise_stock_price = 180.50
exercise_shares = 25
portfolio_value = exercise_stock_price * exercise_shares
print(f"Exercise 1 - Portfolio Value: ${portfolio_value:,.2f}")

# Exercise 2: Calculate required capital
target_shares = 100
current_price = 155.25
required_capital = target_shares * current_price
print(f"Exercise 2 - Required Capital for {target_shares} shares: ${required_capital:,.2f}")

# Exercise 3: Can I afford it?
my_balance = 10000
can_afford = my_balance >= required_capital
print(f"Exercise 3 - Can afford? {can_afford}")

print()
print("✅ Day 1 Complete!")