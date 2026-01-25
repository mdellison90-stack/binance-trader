# Binance Trader (RC 2)

This is an experimental bot for auto trading the binance.com exchange. [@yasinkuyu](https://twitter.com/yasinkuyu)

![Screenshot](https://github.com/yasinkuyu/binance-trader/blob/master/img/screenshot.png)

## Configuration

1. [Signup](https://www.binance.com/?ref=10701111) for Binance
1. Enable Two-factor Authentication
1. Go API Center, [Create New](https://www.binance.com/userCenter/createApi.html) Api Key

        [✓] Read Info [✓] Enable Trading [X] Enable Withdrawals

1. Rename **config.sample.py** to `config.py` / **orders.sample.db** to `orders.db`
1. Get an API and Secret Key, insert into `config.py`

        API key for account access
        api_key = ''
        Secret key for account access
        api_secret = ''

        [API Docs](https://www.binance.com/restapipub.html)

1. Optional: run as an excutable application in Docker containers

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Quick Start

1. Clone the repository:
   ```bash
   git clone https://github.com/yasinkuyu/binance-trader.git
   cd binance-trader
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   
   Or install in development mode with additional tools:
   ```bash
   pip install -r requirements-dev.txt
   ```

3. Or use the Makefile:
   ```bash
   make install       # Production dependencies
   make install-dev   # Development dependencies
   ```

### Alternative: Install as a Package

You can also install the project as a Python package:

```bash
pip install -e .
```

## Requirements

### Python Dependencies

All dependencies are listed in `requirements.txt`:
- requests>=2.28.0

Python 3.7+ with standard library modules:
- os
- sys
- time
- argparse
- threading
- sqlite3
- hashlib
- hmac
- logging

### Development Dependencies

For development, additional tools are available in `requirements-dev.txt`:
- pytest (testing)
- flake8, black, pylint (code quality)
- mypy (type checking)

## Requirements (Legacy)

Legacy installation method (not recommended):

    sudo pip install requests

## Usage

    python trader.py --symbol XVGBTC

    Example parameters

    # Profit mode (default)
    python trader.py --symbol XVGBTC --quantity 300 --profit 1.3
    or by amount
    python trader.py --symbol XVGBTC --amount 0.0022 --profit 3

    # Range mode
    python trader.py --symbol XVGBTC --mode range --quantity 300 --buyprice 0.00000780 --sellprice 0.00000790
    or by amount
    python trader.py --symbol XVGBTC --mode range --amount 0.0022 --buyprice 0.00000780 --sellprice 0.00000790

    --quantity     Buy/Sell Quantity (default 0) (If zero, auto calc)
    --amount       Buy/Sell BTC Amount (default 0)
    --symbol       Market Symbol (default XVGBTC or XVGETH)
    --profit       Target Profit Percentage (default 1.3)
    --stop_loss    Decrease sell price at loss Percentage (default 0)
    --orderid      Target Order Id (default 0)
    --wait_time    Wait Time (seconds) (default 0.7)
    --increasing   Buy Price Increasing  +(default 0.00000001)
    --decreasing   Sell Price Decreasing -(default 0.00000001)
    --prints       Scanning Profit Screen Print (default True)
    --loop         Loop (default 0 unlimited)

    --mode         Working modes profit or range (default profit)
                   profit: Profit Hunter. Find defined profit, buy and sell. (Ex: 1.3% profit)
                   range: Between target two price, buy and sell. (Ex: <= 0.00000780 buy - >= 0.00000790 sell )

    --buyprice     Buy price (Ex: 0.00000780)
    --sellprice    Buy price (Ex: 0.00000790)

    Symbol structure;
        XXXBTC  (Bitcoin)
        XXXETH  (Ethereum)
        XXXBNB  (Binance Coin)
        XXXUSDT (Tether)

    All binance symbols are supported.

    Every coin can be different in --profit and --quantity.
    If quantity is empty --quantity is automatically calculated to the minimum qty.

    Variations;
        trader.py --symbol TBNBTC --quantity 50 --profit 3
        trader.py --symbol NEOBTC --amount 0.1 --profit 1.1
        trader.py --symbol ETHUSDT --quantity 0.3 --profit 1.5
        ...

## Run in a Docker container

Build the Docker image:
```bash
docker build -t binance-trader .
```

Or use Make:
```bash
make docker-build
```

Run the container (you'll need to pass arguments for the trader):
```bash
docker run binance-trader python /app/trader.py --symbol XVGBTC --quantity 300 --profit 1.3
```

Or use Make:
```bash
make docker-run
```

## Development

### Running Tests

```bash
make test
```

### Code Quality

Run linters:
```bash
make lint
```

Format code:
```bash
make format
```

### Clean Build Artifacts

```bash
make clean
```

## DISCLAIMER

    I am not responsible for anything done with this bot.
    You use it at your own risk.
    There are no warranties or guarantees expressed or implied.
    You assume all responsibility and liability.

## Contributing

    Fork this Repo
    Commit your changes (git commit -m 'Add some feature')
    Push to the changes (git push)
    Create a new Pull Request

    Thanks all for your contributions...

    Contributors
        @WeSpeakCrypto
        @afoke
        @omerfarukz
        @plgonzalezrx8

## Troubleshooting

    Filter failure: MIN_NOTIONAL
    https://support.binance.com/hc/en-us/articles/115000594711-Trading-Rule

    Filter failure: PRICE_FILTER
    https://github.com/binance-exchange/binance-official-api-docs/blob/master/rest-api.md

    Timestamp for this request was 1000ms ahead of the server's time.
    https://github.com/yasinkuyu/binance-trader/issues/63#issuecomment-355857901

## Roadmap

    - MACD indicator (buy/sell)
    - Stop-Loss implementation
    - Working modes
      - profit: Find defined profit, buy and sell. (Ex: 1.3% profit)
      - range:  Between target two price, buy and sell. (Ex: <= 0.00100 buy - >= 0.00150 sell )
    - Binance/Bittrex/HitBTC Arbitrage  

    ...

    - October 7, 2017 Beta
    - January 6, 2018 RC
    - January 15, 2018 RC 1
    - January 20, 2018 RC 2

## License

Code released under the [MIT License](https://opensource.org/licenses/MIT).

---
