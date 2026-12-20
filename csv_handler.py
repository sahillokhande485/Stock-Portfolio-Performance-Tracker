
import csv
from pathlib import Path

from calculations import calculate_stock_performance
from validation import get_company_details

BASE_DIR = Path(__file__).parent

FILE_NAME = BASE_DIR / "transactions.csv"
REPORT_FILE = BASE_DIR / "portfolio_summary.csv"


def save_portfolio(portfolio):
    """Save portfolio dictionary to CSV."""

    fieldnames = [
        "ticker",
        "buy_price",
        "current_price",
        "quantity"
    ]

    with open(FILE_NAME, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for ticker, data in portfolio.items():
            writer.writerow({
                "ticker": ticker,
                "buy_price": data["buy_price"],
                "current_price": data["current_price"],
                "quantity": data["quantity"]
            })

    print("Portfolio saved successfully!")


def load_portfolio():
    """Load saved CSV data into a dictionary."""

    portfolio = {}

    try:
        with open(FILE_NAME, "r", newline="", encoding="utf-8-sig") as file:
            reader = csv.DictReader(file)

            for row in reader:
                ticker = row["ticker"].strip().upper()

                portfolio[ticker] = {
                    "buy_price": float(row["buy_price"]),
                    "current_price": float(row["current_price"]),
                    "quantity": int(row["quantity"])
                }

    except FileNotFoundError:
        print("No saved portfolio found. Starting new portfolio.")

    except (ValueError, KeyError) as error:
        raise ValueError(f"Invalid portfolio CSV data: {error}")

    return portfolio


def export_portfolio_report(portfolio):
    """Export detailed portfolio performance report."""

    if not portfolio:
        print("Portfolio is empty. Nothing to export.")
        return

    fieldnames = [
        "ticker",
        "company",
        "sector",
        "buy_price",
        "current_price",
        "quantity",
        "investment",
        "current_value",
        "profit_loss",
        "return_percentage"
    ]

    with open(REPORT_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()

        for ticker, data in portfolio.items():

            result = calculate_stock_performance(
                data["buy_price"],
                data["current_price"],
                data["quantity"]
            )

            details = get_company_details(ticker) or {}

            writer.writerow({
                "ticker": ticker,
                "company": details.get("company", "Unknown"),
                "sector": details.get("sector", "Unknown"),
                "buy_price": data["buy_price"],
                "current_price": data["current_price"],
                "quantity": data["quantity"],
                "investment": result["investment"],
                "current_value": result["current_value"],
                "profit_loss": result["profit_loss"],
                "return_percentage": round(result["percentage"], 2)
            })

    print("\nPortfolio report exported successfully!")
    print("File created:", REPORT_FILE.name)
