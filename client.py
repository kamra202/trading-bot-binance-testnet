class MockBinanceClient:
    def futures_create_order(self, **kwargs):
        return {
            "orderId": 100002,
            "symbol": kwargs["symbol"],
            "side": kwargs["side"],
            "type": kwargs["type"],
            "status": "FILLED",
            "executedQty": kwargs["quantity"],
            "avgPrice": kwargs.get("price"),
            "stopPrice": kwargs.get("stopPrice")
        }
