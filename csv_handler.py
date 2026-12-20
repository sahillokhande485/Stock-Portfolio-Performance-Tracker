
import csv

from calculations import calculate_stock_performance

FILE_NAME = "transactions.csv"
REPORT_FILE = "portfolio_report.csv"


def save_portfolio(portfolio):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = ["ticker", "buy_price", "current_price", "quantity"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(portfolio)

    print("Portfolio saved successfully!")


def load_portfolio():
    portfolio = []

    try:
        with open(FILE_NAME, "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                stock = {
                    "ticker": row["ticker"],
                    "buy_price": float(row["buy_price"]),
                    "current_price": float(row["current_price"]),
                    "quantity": int(row["quantity"])
                }

                portfolio.append(stock)

    except FileNotFoundError:
        print("No saved portfolio found. Starting new portfolio.")

    return portfolio


def export_portfolio_report(portfolio):
    if not portfolio:
        print("Portfolio is empty. Nothing to export.")
        return

    with open(REPORT_FILE, "w", newline="") as file:
        fieldnames = [
            "ticker",
            "buy_price",
            "current_price",
            "quantity",
            "investment",
            "current_value",
            "profit_loss",
            "return_percentage"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for stock in portfolio:
            result = calculate_stock_performance(
                stock["buy_price"],
                stock["current_price"],
                stock["quantity"]
            )

            writer.writerow({
                "ticker": stock["ticker"],
                "buy_price": stock["buy_price"],
                "current_price": stock["current_price"],
                "quantity": stock["quantity"],
                "investment": result["investment"],
                "current_value": result["current_value"],
                "profit_loss": result["profit_loss"],
                "return_percentage": round(result["percentage"], 2)
            })

    print("Portfolio report exported successfully!")
    print("File created:", REPORT_FILE)
