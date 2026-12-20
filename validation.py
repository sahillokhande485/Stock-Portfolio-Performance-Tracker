
import csv
from pathlib import Path

CSV_FILE = Path(__file__).parent / "constituents.csv"


def load_stock_data():
    """Load S&P 500 company details from CSV."""

    stocks = {}

    try:
        with open(
            CSV_FILE,
            mode="r",
            newline="",
            encoding="utf-8-sig"
        ) as file:

            reader = csv.DictReader(file)

            for row in reader:
                ticker = row["Symbol"].strip().upper()

                stocks[ticker] = {
                    "company": row["Security"].strip(),
                    "sector": row["GICS Sector"].strip(),
                    "industry": row["GICS Sub-Industry"].strip(),
                    "headquarters": row["Headquarters Location"].strip(),
                    "exchange": row["Exchange"].strip()
                }

    except FileNotFoundError:
        raise FileNotFoundError(
            "sp500_stocks.csv not found in project folder."
        )

    return stocks


# Load company database
STOCKS = load_stock_data()


def validate_ticker(ticker):
    ticker = ticker.strip().upper()

    if not ticker:
        raise ValueError("Ticker cannot be empty.")

    if ticker not in STOCKS:
        raise ValueError(
            "Invalid ticker. Enter a valid S&P 500 stock symbol."
        )

    return ticker


def get_company_name(ticker):
    return STOCKS[ticker.upper()]["company"]


def get_company_details(ticker):
    return STOCKS.get(ticker.upper())


def validate_price(price):
    try:
        price = float(price)

        if price <= 0:
            raise ValueError

        return price

    except (ValueError, TypeError):
        raise ValueError("Enter a valid positive price.")


def validate_quantity(quantity):
    try:
        quantity = int(quantity)

        if quantity <= 0:
            raise ValueError

        return quantity

    except (ValueError, TypeError):
        raise ValueError("Enter a valid positive whole number.")
