
import csv

FILE_NAME = "transactions.csv"


def save_portfolio(portfolio):
    with open(FILE_NAME, "w", newline="") as file:
        fieldnames = [
            "ticker",
            "buy_price",
            "current_price",
            "quantity"
        ]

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
