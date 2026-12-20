
from calculations import calculate_stock_performance


def add_stock(portfolio, ticker, buy_price, current_price, quantity):
    stock = {
        "ticker": ticker.upper(),
        "buy_price": buy_price,
        "current_price": current_price,
        "quantity": quantity
    }

    portfolio.append(stock)
    print(f"{ticker.upper()} added successfully!")


def view_portfolio(portfolio):
    if not portfolio:
        print("Portfolio is empty.")
        return

    print("\n========== MY PORTFOLIO ==========")

    for stock in portfolio:

        result = calculate_stock_performance(
            stock["buy_price"],
            stock["current_price"],
            stock["quantity"]
        )

        print("\nStock:", stock["ticker"])
        print("Buy Price:", stock["buy_price"])
        print("Current Price:", stock["current_price"])
        print("Quantity:", stock["quantity"])
        print("Investment:", result["investment"])
        print("Current Value:", result["current_value"])
        print("Profit/Loss:", result["profit_loss"])
        print("Return:", round(result["percentage"], 2), "%")


def calculate_portfolio_summary(portfolio):
    total_investment = 0
    total_current_value = 0

    for stock in portfolio:
        result = calculate_stock_performance(
            stock["buy_price"],
            stock["current_price"],
            stock["quantity"]
        )

        total_investment += result["investment"]
        total_current_value += result["current_value"]

    total_profit_loss = total_current_value - total_investment

    if total_investment > 0:
        overall_percentage = (
            total_profit_loss / total_investment
        ) * 100
    else:
        overall_percentage = 0

    return {
        "total_investment": total_investment,
        "total_current_value": total_current_value,
        "total_profit_loss": total_profit_loss,
        "overall_percentage": overall_percentage
    }
