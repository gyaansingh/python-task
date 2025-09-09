import logging
from binance.client import Client
from binance.enums import *
import argparse

# Set up logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger()

class BasicBot:
    def __init__(self, api_key, api_secret, testnet=True):
        self.client = Client(api_key, api_secret, testnet=testnet)
        logger.info("Bot Initialized")

    def place_market_order(self, symbol, side, quantity):
        """Place a market order."""
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_MARKET,
                quantity=quantity
            )
            logger.info(f"Market order placed: {order}")
            self.print_order_details(order)
            return order
        except Exception as e:
            logger.error(f"Error placing market order: {str(e)}")
            return None

    def place_limit_order(self, symbol, side, quantity, price, time_in_force=TIME_IN_FORCE_GTC):
        """Place a limit order."""
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=time_in_force
            )
            logger.info(f"Limit order placed: {order}")
            self.print_order_details(order)
            return order
        except Exception as e:
            logger.error(f"Error placing limit order: {str(e)}")
            return None

    def place_stop_limit_order(self, symbol, side, quantity, stop_price, limit_price, time_in_force=TIME_IN_FORCE_GTC):
        """Place a stop-limit order."""
        try:
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_STOP_MARKET,
                quantity=quantity,
                stopPrice=stop_price,
                price=limit_price,
                timeInForce=time_in_force
            )
            logger.info(f"Stop-Limit order placed: {order}")
            self.print_order_details(order)
            return order
        except Exception as e:
            logger.error(f"Error placing stop-limit order: {str(e)}")
            return None

    def print_order_details(self, order):
        """Print detailed order information."""
        logger.info(f"Order ID: {order['orderId']}")
        logger.info(f"Status: {order['status']}")
        logger.info(f"Executed Quantity: {order['executedQty']}")
        logger.info(f"Price: {order['price']}")
        logger.info(f"Time: {order['time']}")
        logger.info(f"Order Type: {order['type']}")

    def handle_user_input(self):
        """Handle user input via CLI."""
        parser = argparse.ArgumentParser(description="Binance Trading Bot")
        parser.add_argument("symbol", help="Trading symbol (e.g., BTCUSDT)")
        parser.add_argument("side", choices=['BUY', 'SELL'], help="Order side: BUY or SELL")
        parser.add_argument("quantity", type=float, help="Quantity to trade")
        
        # For Limit orders
        parser.add_argument("--price", type=float, help="Price for limit orders (optional)")

        # For Stop-Limit orders
        parser.add_argument("--stop_price", type=float, help="Stop price for Stop-Limit orders")
        parser.add_argument("--limit_price", type=float, help="Limit price for Stop-Limit orders")
        
        args = parser.parse_args()

        if args.stop_price and args.limit_price:
            order = self.place_stop_limit_order(args.symbol, args.side, args.quantity, args.stop_price, args.limit_price)
        elif args.price:
            order = self.place_limit_order(args.symbol, args.side, args.quantity, args.price)
        else:
            order = self.place_market_order(args.symbol, args.side, args.quantity)

        if order:
            logger.info(f"Order successfully placed: {order}")
        else:
            logger.error("Failed to place order")

if __name__ == "__main__":
    # Replace with your Binance API credentials
    API_KEY = 'your_api_key'
    API_SECRET = 'your_api_secret'
    
    # Initialize the bot with testnet
    bot = BasicBot(API_KEY, API_SECRET)

    # Start the bot to handle user input
    bot.handle_user_input()
