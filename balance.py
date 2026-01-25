#!/usr/bin/env python3
# -*- coding: UTF-8 -*-
# @yasinkuyu

import sys
import os

# Try to import from installed package first, fall back to local development
try:
    from app.BinanceAPI import BinanceAPI
    import app.config as config
except ImportError:
    # For local development, add app directory to path
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'app'))
    from BinanceAPI import BinanceAPI
    import config

class Binance:

    def __init__(self):
        self.client = BinanceAPI(config.api_key, config.api_secret)

    def balances(self):
        balances = self.client.get_account()

        for balance in balances['balances']:
            if float(balance['locked']) > 0 or float(balance['free']) > 0:
                print('%s: %s' % (balance['asset'], balance['free']))

    def balance(self, asset="BTC"):
        balances = self.client.get_account()

        balances['balances'] = {item['asset']: item for item in balances['balances']}

        print(balances['balances'][asset]['free'])

    def orders(self, symbol, limit):
        orders = self.client.get_open_orders(symbol, limit)
        print(orders)

    def tickers(self):
        return self.client.get_all_tickers()

    def server_time(self):
        return self.client.get_server_time()

    def openorders(self):
        return self.client.get_open_orders()

    def profits(self, asset='BTC'):

        coins = self.client.get_products()

        for coin in coins['data']:

            if coin['quoteAsset'] == asset:

                orders = self.client.get_order_books(coin['symbol'], 5)
                lastBid = float(orders['bids'][0][0]) #last buy price (bid)
                lastAsk = float(orders['asks'][0][0]) #last sell price (ask)

                profit = (lastAsk - lastBid) /  lastBid * 100

                print('%.2f%% profit : %s (bid:%.8f-ask%.8f)' % (profit, coin['symbol'], lastBid, lastAsk))

def main():
    try:

        m = Binance()

        print('1 -) Print orders')
        print('2 -) Scan profits')
        print('3 -) List balances')
        print('4 -) Check balance')
        print('Enter option number: Ex: 2')

        option = input()

        if option == '1':

            print('Enter symbol: Ex: XVGBTC')

            symbol = input()

            # Orders
            print('%s Orders' % (symbol))
            m.orders(symbol, 10)

        elif option == '3':
            m.balances()
        elif option == '4':

            print('Enter asset: Ex: BTC')

            symbol = input()

            print('%s balance' % (symbol))

            m.balance(symbol)
        else:

            print('Enter Asset (Ex: BTC, ETC, BNB, USDT)')

            asset = input()

            print('Profits scanning...')
            m.profits(asset)

    except Exception as e:
        print('Exception: %s' % e)

if __name__ == '__main__':
    main()

