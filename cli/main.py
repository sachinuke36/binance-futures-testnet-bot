import logging
import json
from bot.orders import OrderManager
from bot.logger import setup_logger


def main():
    setup_logger()
    om = OrderManager()

    try:
        symbol = input("Enter trading pair symbol (e.g., BTCUSDT): ").upper()
        side = input("Enter order side (BUY/SELL): ").upper()
        order_type = input("Enter order type (MARKET / LIMIT / STOP_LIMIT): ").upper()
        quantity = float(input("Enter quantity: "))

        if order_type == "LIMIT":
            price = float(input("Enter price for limit order: "))
            result = om.place_limit_order(symbol, side, quantity, price)

        elif order_type == "MARKET":
            result = om.place_market_order(symbol, side, quantity)
        
        elif order_type == "STOP_LIMIT":
            stop_price = float(input("Enter stop price: "))
            limit_price = float(input("Enter limit price: "))
            result = om.place_stop_limit_order(
                symbol, side, quantity, stop_price, limit_price
            )

        else:
            raise ValueError("Order type must be LIMIT or MARKET")

        # Order status feedback
        if "status" in result:
         if result["status"] == "FILLED":
            print("✅ Order fully executed")
         else:
            print(f"⏳ Order status: {result['status']}")

        elif "algoStatus" in result:
         print(f"⏳ Conditional order status: {result['algoStatus']}")


        print("\nOrder Details:")
        print(json.dumps(result, indent=2))

    except ValueError as e:
        print(f"❌ Input error: {e}")
    except Exception as e:
        logging.error(f"Unexpected error: {e}")
        print("❌ Failed to place order. Check logs for details.")


if __name__ == "__main__":
    main()
