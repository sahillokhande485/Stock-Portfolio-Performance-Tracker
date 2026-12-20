
from calculations import calculate_stock_performance


# 1. Add Stock
def add_stock(portfolio, ticker, buy_price, current_price, quantity):

    stock = {
        "ticker": ticker.upper(),
        "buy_price": buy_price,
        "current_price": current_price,
        "quantity": quantity
    }

    portfolio.append(stock)

    print(ticker.upper(), "added successfully!")


# 2. View Portfolio in Table Format
def view_portfolio(portfolio):

    if not portfolio:
        print("Portfolio is empty.")
        return

    print("\n" + "=" * 100)
    print("                         MY STOCK PORTFOLIO")
    print("=" * 100)

    print(
        f"{'Stock':<10}"
        f"{'Buy Price':>12}"
        f"{'Current':>12}"
        f"{'Qty':>8}"
        f"{'Investment':>14}"
        f"{'Current Val':>14}"
        f"{'P/L':>12}"
        f"{'Return %':>10}"
    )

    print("-" * 100)

    for stock in portfolio:

        result = calculate_stock_performance(
            stock["buy_price"],
            stock["current_price"],
            stock["quantity"]
        )

        print(
            f"{stock['ticker']:<10}"
            f"{stock['buy_price']:>12.2f}"
            f"{stock['current_price']:>12.2f}"
            f"{stock['quantity']:>8}"
            f"{result['investment']:>14.2f}"
            f"{result['current_value']:>14.2f}"
            f"{result['profit_loss']:>12.2f}"
            f"{result['percentage']:>10.2f}"
        )

    print("=" * 100)


# 3. Calculate Portfolio Summary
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


# 4. Delete Stock
def delete_stock(portfolio, ticker):

    for stock in portfolio:

        if stock["ticker"] == ticker.upper():

            portfolio.remove(stock)

            print(ticker.upper(), "deleted successfully!")
            return

    print("Stock not found.")


# 5. Update Stock Price
def update_stock_price(portfolio, ticker, new_price):

    for stock in portfolio:

        if stock["ticker"] == ticker.upper():

            stock["current_price"] = new_price

            print(ticker.upper(), "price updated successfully!")
            return

    print("Stock not found.")
