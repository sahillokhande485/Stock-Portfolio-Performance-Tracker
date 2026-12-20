
def validate_ticker(ticker):
    ticker = ticker.strip()

    if not ticker:
        raise ValueError("Stock ticker cannot be empty.")

    if not ticker.isalpha():
        raise ValueError("Ticker must contain letters only.")

    return ticker.upper()
def validate_price(price):

    try:
        price = float(price)

        if price <= 0:
            raise ValueError("Price must be greater than zero.")

        return price

    except ValueError:
        raise ValueError("Please enter a valid positive price.")


def validate_quantity(quantity):

    try:
        quantity = int(quantity)

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        return quantity

    except ValueError:
        raise ValueError("Please enter a valid positive integer.")
