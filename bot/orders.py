import logging

class OrderHandler:
    def __init__(self, client):
        self.client = client
        self.logger = logging.getLogger(__name__)

    def submit_order(self, symbol, side, order_type, quantity, price=None):
        data = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity
        }

        if order_type.upper() == "LIMIT":
            data["price"] = price
            data["timeInForce"] = "GTC"

        self.logger.info(f"Submitting order: {data}")
        response = self.client.place_order(**data)
        self._print_summary(response)
        return response

    def _print_summary(self, res):
        print("\nORDER SUMMARY:")
        print(f"Order ID: {res.get('orderId')}")
        print(f"Status: {res.get('status')}")
        print(f"Executed Qty: {res.get('executedQty')}")
        print(f"Avg Price: {res.get('avgPrice')}")
