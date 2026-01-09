from binance.enums import *
from bot.client import BinanceClient
import logging

class OrderManager:
    def __init__(self):
        self.client = BinanceClient().client
        self.logger = logging.getLogger()
        
    def _validate_notional(self, symbol, quantity, price=None, order_type=None):
      price = float(self.client.futures_mark_price(symbol=symbol)["markPrice"])
      notional = price * quantity
      if notional < 100:
        raise ValueError(
            f"Order notional {notional:.2f} USDT is below minimum 100 USDT"
        )
        
    def _validate_stop_limit(self, symbol, side, stop_price, limit_price):
     mark_price = float(
        self.client.futures_mark_price(symbol=symbol)["markPrice"]
        )

     if side == SIDE_BUY:
        if stop_price <= mark_price:
            raise ValueError(
                f"BUY stop price must be above market price ({mark_price})"
            )
        if limit_price < stop_price:
            raise ValueError(
                "Limit price must be >= stop price for BUY stop-limit"
            )

     elif side == SIDE_SELL:
        if stop_price >= mark_price:
            raise ValueError(
                f"SELL stop price must be below market price ({mark_price})"
            )
        if limit_price > stop_price:
            raise ValueError(
                "Limit price must be <= stop price for SELL stop-limit"
            )


    def place_limit_order(self, symbol, side, quantity, price):
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_LIMIT,
                timeInForce=TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=price
            )
            self.logger.info(f"Placed limit order: {order}")
            return order
        except Exception as e:
            self.logger.error(f"Error placing limit order: {e}")
            raise

    def place_market_order(self, symbol, side, quantity):
        try:
            self._validate_notional(symbol, quantity)
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_MARKET,
                quantity=quantity,
            )
            self.logger.info(f"Placed market order: {order}")
            return order
        except Exception as e:
            self.logger.error(f"Error placing market order: {e}")
            raise
    
    def place_stop_limit_order(self, symbol, side, quantity, stop_price, limit_price):
        try:
            # Validate using limit price
            self._validate_stop_limit(symbol, side, stop_price, limit_price)
            self._validate_notional(symbol, quantity, limit_price)

            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type="STOP",
                timeInForce=TIME_IN_FORCE_GTC,
                quantity=quantity,
                price=limit_price,
                stopPrice=stop_price,
                workingType="MARK_PRICE"
            )

            self.logger.info(f"Placed stop-limit order: {order}")
            return order
        except Exception as e:
            self.logger.error(f"Stop-limit order error: {e}")
            raise