import requests
import os
import datetime
import random

BOT_TOKEN = os.environ.get("BOT_TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

TELEGRAM_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

symbols = [
    "EURUSD", "GBPUSD", "USDJPY",
    "USDCHF", "USDCAD", "AUDUSD",
    "NZDUSD", "BTCUSD"
]

signals_sent_today = 0
today_date = None

def london_newyork_session():
    now = datetime.datetime.utcnow()
    hour = now.hour
    # London + New York UTC window approx
    return 7 <= hour <= 22

def generate_fake_signal(symbol):
    direction = random.choice(["BUY", "SELL"])
    entry = round(random.uniform(1.0, 2.0), 5)
    sl = round(entry - 0.0020 if direction == "BUY" else entry + 0.0020, 5)
    tp = round(entry + 0.0040 if direction == "BUY" else entry - 0.0040, 5)
    lot = 0.03

    message = f"""
🔥 SNIPER SETUP 🔥

Pair: {symbol}
Direction: {direction}
Entry: {entry}
Stop Loss: {sl}
Take Profit: {tp}
Lot Size: {lot}
Risk: 10%
RR: 1:2

Execute on MT5.
"""
    return message

def send_signal(message):
    requests.post(TELEGRAM_URL, data={
        "chat_id": CHAT_ID,
        "text": message
    })

def main():
    global signals_sent_today, today_date

    now = datetime.datetime.utcnow().date()

    if today_date != now:
        today_date = now
        signals_sent_today = 0

    if signals_sent_today >= 2:
        return

    if london_newyork_session():
        symbol = random.choice(symbols)
        message = generate_fake_signal(symbol)
        send_signal(message)
        signals_sent_today += 1

if __name__ == "__main__":
    main()
