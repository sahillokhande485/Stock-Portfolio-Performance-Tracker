
from csv_handler import save_portfolio, load_portfolio

from portfolio import (
    add_stock,
    view_portfolio,
    calculate_portfolio_summary
)

from validation import (
    validate_ticker,
    validate_price,
    validate_quantity
)

portfolio = load_portfolio()

while True:

    print("\n===== STOCK PORTFOLIO TRACKER =====")

    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Portfolio Summary")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        try:
            ticker = validate_ticker(input("Enter stock ticker: "))

            buy_price = validate_price(
                input("Enter buying price: ")
            )

            current_price = validate_price(
                input("Enter current price: ")
            )

            quantity = validate_quantity(
                input("Enter quantity: ")
            )

            add_stock(
                portfolio,
                ticker,
                buy_price,
                current_price,
                quantity
            )

        except ValueError as error:
            print("Error:", error)

    elif choice == "2":

        view_portfolio(portfolio)

    elif choice == "3":

        summary = calculate_portfolio_summary(portfolio)

        print("\n===== PORTFOLIO SUMMARY =====")
        print("Total Investment:", summary["total_investment"])
        print("Current Value:", summary["total_current_value"])
        print("Profit/Loss:", summary["total_profit_loss"])
        print("Return:", round(summary["overall_percentage"], 2), "%")

    elif choice == "4":

        save_portfolio(portfolio)

        print("Thank you for using Stock Portfolio Tracker!")
        break

    else:
        print("Invalid choice. Please try again.")
