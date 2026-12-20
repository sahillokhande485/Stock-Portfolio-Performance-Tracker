
from validation import get_company_details
from calculations import calculate_stock_performance


def add_stock(portfolio, ticker, buy_price, current_price, quantity):

    portfolio[ticker] = {
        "buy_price": buy_price,
        "current_price": current_price,
        "quantity": quantity
    }

    print(f"{ticker} added successfully!")


def view_portfolio(portfolio):

    if not portfolio:
        print("\nYour portfolio is empty.")
        return

    print("\n" + "=" * 150)
    print("MY S&P 500 STOCK PORTFOLIO".center(150))
    print("=" * 150)

    print(
        f"{'Ticker':<8}"
        f"{'Company':<28}"
        f"{'Sector':<25}"
        f"{'Buy Price':>12}"
        f"{'Current':>12}"
        f"{'Qty':>7}"
        f"{'Investment':>14}"
        f"{'Current Val':>14}"
        f"{'P/L':>12}"
        f"{'Return %':>11}"
    )

    print("-" * 150)

    for ticker, data in portfolio.items():

        details = get_company_details(ticker) or {}

        company = details.get("company", "Unknown")
        sector = details.get("sector", "Unknown")

        performance = calculate_stock_performance(
            data["buy_price"],
            data["current_price"],
            data["quantity"]
        )

        print(
            f"{ticker:<8}"
            f"{company[:27]:<28}"
            f"{sector[:24]:<25}"
            f"{data['buy_price']:>12.2f}"
            f"{data['current_price']:>12.2f}"
            f"{data['quantity']:>7}"
            f"{performance['investment']:>14.2f}"
            f"{performance['current_value']:>14.2f}"
            f"{performance['profit_loss']:>12.2f}"
            f"{performance['percentage']:>11.2f}"
        )

    print("=" * 150)


def calculate_portfolio_summary(portfolio):

    total_investment = 0
    total_current_value = 0
    sector_summary = {}

    for ticker, data in portfolio.items():

        performance = calculate_stock_performance(
            data["buy_price"],
            data["current_price"],
            data["quantity"]
        )

        investment = performance["investment"]
        current_value = performance["current_value"]

        total_investment += investment
        total_current_value += current_value

        details = get_company_details(ticker) or {}
        sector = details.get("sector", "Unknown")

        if sector not in sector_summary:
            sector_summary[sector] = {
                "investment": 0,
                "current_value": 0
            }

        sector_summary[sector]["investment"] += investment
        sector_summary[sector]["current_value"] += current_value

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
        "overall_percentage": overall_percentage,
        "sector_summary": sector_summary
    }


def delete_stock(portfolio, ticker):

    if ticker in portfolio:
        del portfolio[ticker]
        print(f"{ticker} deleted successfully!")
        return True

    return False


def update_stock_price(portfolio, ticker, new_price):

    if ticker in portfolio:
        portfolio[ticker]["current_price"] = new_price
        print(f"{ticker} price updated successfully!")
        return True

    return False
