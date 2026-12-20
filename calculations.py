
def calculate_investment(buy_price, quantity):
    return buy_price * quantity


def calculate_current_value(current_price, quantity):
    return current_price * quantity


def calculate_profit_loss(investment, current_value):
    return current_value - investment


def calculate_percentage(profit_loss, investment):
    if investment == 0:
        return 0

    return (profit_loss / investment) * 100


def calculate_stock_performance(buy_price, current_price, quantity):

    investment = calculate_investment(buy_price, quantity)

    current_value = calculate_current_value(
        current_price, quantity
    )

    profit_loss = calculate_profit_loss(
        investment, current_value
    )

    percentage = calculate_percentage(
        profit_loss, investment
    )

    return {
        "investment": investment,
        "current_value": current_value,
        "profit_loss": profit_loss,
        "percentage": percentage
    }
