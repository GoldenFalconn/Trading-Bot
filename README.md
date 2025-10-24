# Simplified Trading Bot (Binance Futures Testnet)

This project implements a simplified trading bot in Python to interact with the Binance Futures Testnet API. It is designed to meet the requirements of the task, supporting both **Market** and **Limit** orders on the USDT-M Futures market through a basic Command Line Interface (CLI).

## Requirements

* Python 3.8+
* Binance Connector Library (`python-binance`)

## Setup and Installation

1.  **Clone the Repository:**
    ```bash
    git clone [YOUR_GITHUB_REPO_URL]
    cd simplified-trading-bot
    ```

2.  **Create a Virtual Environment (Recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On macOS/Linux
    .\venv\Scripts\activate   # On Windows
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## API Key Configuration

1.  **Obtain Testnet Credentials:**
    * Navigate to the **Binance Futures Testnet** URL: `https://testnet.binancefuture.com/`
    * Log in and go to **API Management**.
    * Delete any existing keys and **Create a new HMAC Key**.
    * Ensure the key is generated with the **Futures trading permission enabled** (it may be a single "Enable Trading" option after you have a funded account).

2.  **Configure `config.py`:**
    * Create a file named `config.py` in the root directory.
    * Add your generated **Testnet** API Key and Secret to this file:

    ```python
    # config.py
    API_KEY = "YOUR_GENERATED_TESTNET_API_KEY"
    API_SECRET = "YOUR_GENERATED_TESTNET_SECRET_KEY"
    ```
    *(Note: The submitted `config.py` file uses placeholders for security.)*

## Running the Bot

Execute the main script from your terminal:

```bash
python basic_bot.py