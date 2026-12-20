
from csv_handler import save_portfolio, load_portfolio

from portfolio import (
    add_stock,
    view_portfolio,
    calculate_portfolio_summary,
    delete_stock,
    update_stock_price
)

from validation import (
    validate_ticker,
    validate_price,
    validate_quantity
)


# Load saved portfolio
portfolio = load_portfolio()


while True:

    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Portfolio Summary")
    print("4. Exit")
    print("5. Delete Stock")
    print("6. Update Stock Price")

    choice = input("Enter your choice: ")


    # 1. Add Stock
    if choice == "1":

        try:
            ticker = validate_ticker(input("Enter stock ticker: "))
            buy_price = validate_price(input("Enter buying price: "))
            current_price = validate_price(input("Enter current price: "))
            quantity = validate_quantity(input("Enter quantity: "))

            add_stock(
                portfolio,
                ticker,
                buy_price,
                current_price,
                quantity
            )

            save_portfolio(portfolio)

        except ValueError as error:
            print("Error:", error)


    # 2. View Portfolio
    elif choice == "2":

        view_portfolio(portfolio)


    # 3. Portfolio Summary
    elif choice == "3":

        summary = calculate_portfolio_summary(portfolio)

        print("\n===== PORTFOLIO SUMMARY =====")
        print("Total Investment:", summary["total_investment"])
        print("Current Value:", summary["total_current_value"])
        print("Profit/Loss:", summary["total_profit_loss"])
        print("Return:", round(summary["overall_percentage"], 2), "%")


    # 4. Exit
    elif choice == "4":

        save_portfolio(portfolio)

        print("Thank you for using Stock Portfolio Tracker!")
        break


    # 5. Delete Stock
    elif choice == "5":

        try:
            ticker = validate_ticker(input("Enter ticker to delete: "))

            original_length = len(portfolio)

            delete_stock(portfolio, ticker)

            if len(portfolio) < original_length:
                save_portfolio(portfolio)

        except ValueError as error:
            print("Error:", error)


    # 6. Update Stock Price
    elif choice == "6":

        try:
            ticker = validate_ticker(input("Enter ticker to update: "))
            new_price = validate_price(input("Enter new current price: "))

            original_price = None

            for stock in portfolio:
                if stock["ticker"] == ticker:
                    original_price = stock["current_price"]
                    break

            update_stock_price(portfolio, ticker, new_price)

            if original_price is not None:
                save_portfolio(portfolio)

        except ValueError as error:
            print("Error:", error)


    # Invalid Choice
    else:

        print("Invalid choice. Please try again.")
