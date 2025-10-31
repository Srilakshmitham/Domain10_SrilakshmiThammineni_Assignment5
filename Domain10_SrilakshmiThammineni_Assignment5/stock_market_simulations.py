import random

class Stock:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def update_price(self):
        # Random price fluctuation: ±10%
        change_percent = random.uniform(-0.1, 0.1)
        self.price += self.price * change_percent
        self.price = round(max(self.price, 1), 2)


class Portfolio:
    def __init__(self, balance=10000):
        self.balance = balance
        self.holdings = {}  # {stock_name: quantity}

    def buy(self, stock, quantity):
        cost = stock.price * quantity
        if cost > self.balance:
            print("❌ Not enough balance!")
        else:
            self.balance -= cost
            self.holdings[stock.name] = self.holdings.get(stock.name, 0) + quantity
            print(f"✅ Bought {quantity} shares of {stock.name} at ₹{stock.price}")

    def sell(self, stock, quantity):
        if stock.name not in self.holdings or self.holdings[stock.name] < quantity:
            print("❌ Not enough shares to sell!")
        else:
            self.holdings[stock.name] -= quantity
            self.balance += stock.price * quantity
            print(f"✅ Sold {quantity} shares of {stock.name} at ₹{stock.price}")


class Market:
    def __init__(self):
        self.stocks = [
            Stock("AlphaCorp", 120),
            Stock("BetaLtd", 75),
            Stock("GammaTech", 200)
        ]

    def update_market(self):
        for stock in self.stocks:
            stock.update_price()

    def display(self):
        print("\n=== Market Prices ===")
        for stock in self.stocks:
            print(f"{stock.name}: ₹{stock.price}")


def run_simulation():
    market = Market()
    portfolio = Portfolio()

    while True:
        market.display()
        print("\n💰 Balance:", round(portfolio.balance, 2))
        print("📊 Holdings:", portfolio.holdings)
        print("\nOptions: 1) Buy  2) Sell  3) Next Day  4) Exit")
        
        choice = input("Enter choice: ")

        if choice == '1':
            stock_name = input("Enter stock name: ")
            qty = int(input("Enter quantity: "))
            stock = next((s for s in market.stocks if s.name == stock_name), None)
            if stock:
                portfolio.buy(stock, qty)
            else:
                print("❌ Stock not found.")
        
        elif choice == '2':
            stock_name = input("Enter stock name: ")
            qty = int(input("Enter quantity: "))
            stock = next((s for s in market.stocks if s.name == stock_name), None)
            if stock:
                portfolio.sell(stock, qty)
            else:
                print("❌ Stock not found.")
        
        elif choice == '3':
            market.update_market()
            print("\n📈 Market updated for next day!\n")
        
        elif choice == '4':
            print("👋 Exiting simulation.")
            break
        
        else:
            print("Invalid option! Try again.")


if __name__ == "__main__":
    run_simulation()
