import click
from bot.client import BinanceClient
from bot.orders import OrderHandler
from bot.validators import validate_side, validate_order_type
from bot.logging_config import setup_logging
import os
from dotenv import load_dotenv

load_dotenv()
setup_logging()

@click.command()
@click.option("--symbol", prompt=True, help="Trading symbol e.g., BTCUSDT")
@click.option("--side", prompt=True, callback=validate_side, help="BUY or SELL")
@click.option("--order_type", prompt=True, callback=validate_order_type, help="MARKET or LIMIT")
@click.option("--quantity", prompt=True, type=float)
@click.option("--price", type=float, required=False, help="Required if LIMIT")
def main(symbol, side, order_type, quantity, price):
    api_key = os.getenv("BINANCE_API_KEY")
    api_secret = os.getenv("BINANCE_API_SECRET")
    
    if order_type == "LIMIT" and not price:
        raise click.BadParameter("Price required for LIMIT orders.")

    client = BinanceClient(api_key, api_secret)
    handler = OrderHandler(client)
    handler.submit_order(symbol, side, order_type, quantity, price)

if __name__ == "__main__":
    main()
