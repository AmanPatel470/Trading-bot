import click

def validate_side(_, __, value):
    val = value.upper()
    if val not in ["BUY", "SELL"]:
        raise click.BadParameter("Side must be BUY or SELL.")
    return val

def validate_order_type(_, __, value):
    val = value.upper()
    if val not in ["MARKET", "LIMIT"]:
        raise click.BadParameter("Order type must be MARKET or LIMIT.")
    return val
