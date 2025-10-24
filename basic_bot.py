# basic_bot.py

from binance.client import Client
from binance.exceptions import BinanceAPIException
import logging
import sys
import io # Used for robust UTF-8 stream handling

# Import credentials from config.py
try:
    from config import API_KEY, API_SECRET
except ImportError:
    print("Error: config.py not found or incomplete. Please create it.")
    sys.exit(1)


# --- Configuration & Logging Setup (FINAL, ROBUST FIX) ---

# Use io.TextIOWrapper to force UTF-8 output for the console stream,
# which fixes the UnicodeEncodeError in older Python versions (pre-3.9).
try:
    # Set up the console handler with forced UTF-8 encoding
    console_stream = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    console_handler = logging.StreamHandler(console_stream)
except Exception:
    # Fallback if the above method fails (e.g., if sys.stdout.buffer is not available)
    console_handler = logging.StreamHandler(sys.stdout)


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler("trading_bot.log"),
        console_handler # Use the specially configured handler
    ]
)

class BasicBot:
    """
    A simplified trading bot for the Binance Futures Testnet (USDT-M).
    Implements core functionality for market and limit orders.
    """
    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret
        self.client = None
        self._initialize_client()

    def _initialize_client(self):
        """Initializes the Binance Futures Testnet client and verifies connection."""
        try:
            self.client = Client(self.api_key, self.api_secret, tld='com')
            
            # CRITICAL: Manually override the API URL for the Futures Testnet API
            self.client.API_URL = 'https://testnet.binancefuture.com/fapi'

            # Use a Futures public endpoint (futures_time) to verify connectivity
            self.client.futures_ping() # Quick check
            server_time = self.client.futures_time() 
            
            logging.info(f"✅ Successfully connected to Binance Futures Testnet. Server time: {server_time['serverTime']}")
            
        except Exception as e:
            logging.error(f"❌ Failed to initialize Binance Client: {e}")
            raise

    def place_order(self, symbol, side, type, quantity, price=None):
        """
        Generic function to place a futures order, handling logging and error handling.
        """
        params = {
            'symbol': symbol,
            'side': side.upper(), # BUY or SELL
            'type': type.upper(), # MARKET or LIMIT
            'quantity': quantity
        }
        
        if type.upper() == 'LIMIT' and price is not None:
            # TIME_IN_FORCE is mandatory for LIMIT orders
            params['timeInForce'] = 'GTC' # Good 'Til Canceled
            params['price'] = str(price) # Ensure price is formatted as a string for precision
        
        # Log the request details
        logging.info(f"➡️ Attempting to place order: {params}")

        try:
            # Use the futures-specific client method
            order = self.client.futures_create_order(**params)
            logging.info(f"✅ Order successful. Details: Order ID {order.get('orderId')}, Status: {order.get('status')}")
            return order
        except BinanceAPIException as e:
            logging.error(f"❌ Binance API Error placing order: {e}")
            return None
        except Exception as e:
            logging.error(f"❌ An unexpected error occurred while placing order: {e}")
            return None

    def place_market_order(self, symbol, side, quantity):
        """Places a MARKET order."""
        return self.place_order(symbol, side, 'MARKET', quantity)

    def place_limit_order(self, symbol, side, quantity, price):
        """Places a LIMIT order."""
        return self.place_order(symbol, side, 'LIMIT', quantity, price)


# --- Command-Line Interface (CLI) Implementation ---

def run_cli(bot):
    """Runs a simple command-line interface for the bot."""
    print("\n======================================")
    print("  Simplified Trading Bot CLI (Futures)")
    print("======================================")
    print("Commands: market, limit, exit")
    
    while True:
        try:
            command = input("\nEnter command (market/limit/exit): ").lower().strip()
            
            if command == 'exit':
                print("👋 Exiting bot. Goodbye!")
                break
            
            if command in ['market', 'limit']:
                # Common inputs
                symbol = input("  Enter SYMBOL (e.g., BTCUSDT): ").upper().strip()
                side = input("  Enter SIDE (BUY or SELL): ").upper().strip()
                quantity = float(input("  Enter QUANTITY: "))
                
                if side not in ['BUY', 'SELL']:
                    print("🚨 Invalid side. Use BUY or SELL.")
                    continue
                if quantity <= 0:
                    print("🚨 Quantity must be positive.")
                    continue
                
                if command == 'market':
                    bot.place_market_order(symbol, side, quantity)
                    
                elif command == 'limit':
                    price = float(input("  Enter PRICE: "))
                    if price <= 0:
                        print("🚨 Price must be positive.")
                        continue
                    bot.place_limit_order(symbol, side, quantity, price)
                    
            else:
                print("❓ Unknown command. Please use market, limit, or exit.")

        except ValueError:
            logging.warning("⚠️ Invalid input. Please enter valid numbers for quantity/price.")
        except Exception as e:
            logging.error(f"❌ An error occurred in the CLI loop: {e}")


# --- Main Execution ---
if __name__ == '__main__':
    # Initial check for placeholders
    if API_KEY == "YOUR_GENERATED_TESTNET_API_KEY" or API_SECRET == "YOUR_GENERATED_TESTNET_SECRET_KEY":
        logging.critical("🛑 CRITICAL: Please update API_KEY and API_SECRET in config.py before running.")
        sys.exit(1)

    try:
        # Instantiate the bot
        bot = BasicBot(API_KEY, API_SECRET)
        # Start the CLI
        run_cli(bot)
        
    except Exception as e:
        # Final catch for critical failure
        logging.critical(f"🛑 Bot failed to start: {e}")