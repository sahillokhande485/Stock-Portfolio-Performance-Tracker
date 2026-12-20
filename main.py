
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
    validate_quantity,
    get_company_name,
    get_company_details
)

from csv_handler import (
    save_portfolio,
    load_portfolio,
    export_portfolio_report
)


def display_menu():
    print("\n========== STOCK PORTFOLIO TRACKER ==========")
    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Portfolio Summary")
    print("4. Exit")
    print("5. Delete Stock")
    print("6. Update Stock Price")
    print("7. Export Portfolio Report")
    print("=============================================")


# Load saved portfolio
portfolio = load_portfolio()

print("\nWelcome to Stock Portfolio Performance Tracker!")
print("Portfolio data loaded successfully.")


while True:

    display_menu()

    choice = input("Enter your choice (1-7): ").strip()

    # 1. Add Stock
    if choice == "1":

        try:
            ticker = validate_ticker(
                input("Enter stock ticker: ")
            )

            details = get_company_details(ticker)

            print("\n========== COMPANY DETAILS ==========")
            print("Ticker:", ticker)
            print("Company:", get_company_name(ticker))
            print("Sector:", details["sector"])
            print("Industry:", details["industry"])
            print("Headquarters:", details["headquarters"])
            print("Exchange:", details["exchange"])
            print("=====================================")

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

            save_portfolio(portfolio)

            print("\nStock added successfully!")

        except ValueError as error:
            print("Error:", error)

        except Exception as error:
            print("Something went wrong:", error)

    # 2. View Portfolio
    elif choice == "2":

        if portfolio:
            view_portfolio(portfolio)
        else:
            print("\nYour portfolio is empty.")

    # 3. Portfolio Summary
    elif choice == "3":

        if portfolio:

            summary = calculate_portfolio_summary(portfolio)

            print("\n========== PORTFOLIO SUMMARY ==========")

            print(
                "Total Investment:",
                round(summary["total_investment"], 2)
            )

            print(
                "Total Current Value:",
                round(summary["total_current_value"], 2)
            )

            print(
                "Total Profit/Loss:",
                round(summary["total_profit_loss"], 2)
            )

            print(
                "Overall Return:",
                round(summary["overall_percentage"], 2),
                "%"
            )

            print("\n========== SECTOR-WISE SUMMARY ==========")

            for sector, values in summary["sector_summary"].items():

                profit_loss = (
                    values["current_value"] - values["investment"]
                )

                print("\nSector:", sector)

                print(
                    "Investment:",
                    round(values["investment"], 2)
                )

                print(
                    "Current Value:",
                    round(values["current_value"], 2)
                )

                print(
                    "Profit/Loss:",
                    round(profit_loss, 2)
                )

            print("\n========================================")

        else:
            print("\nYour portfolio is empty.")

    # 4. Exit
    elif choice == "4":

        save_portfolio(portfolio)

        print("\nThank you for using Stock Portfolio Tracker.")
        break

    # 5. Delete Stock
    elif choice == "5":

        ticker = input("Enter ticker to delete: ").strip().upper()

        if ticker in portfolio:

            delete_stock(portfolio, ticker)
            save_portfolio(portfolio)

            print("\nStock deleted successfully!")

        else:
            print("\nStock not found in your portfolio.")

    # 6. Update Stock Price
    elif choice == "6":

        try:
            ticker = validate_ticker(
                input("Enter ticker to update: ")
            )

            if ticker in portfolio:

                new_price = validate_price(
                    input("Enter new current price: ")
                )

                update_stock_price(
                    portfolio,
                    ticker,
                    new_price
                )

                save_portfolio(portfolio)

                print("\nStock price updated successfully!")

            else:
                print("\nStock not found in your portfolio.")

        except ValueError as error:
            print("Error:", error)

    # 7. Export Portfolio Report
    elif choice == "7":

        if portfolio:
            export_portfolio_report(portfolio)
        else:
            print("\nYour portfolio is empty. Nothing to export.")

    # Invalid choice
    else:
        print("\nInvalid choice! Enter a number between 1 and 7.")
