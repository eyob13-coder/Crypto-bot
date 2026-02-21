import schedule
import time
from monitors.crypto import get_btc_price
from services.telegram_service import send_message
from config import TOKEN, CHAT_ID

THRESHOLD = 50000  # change if needed

def check_price():
    price = get_btc_price()
    print("Current BTC:", price)

    if price > THRESHOLD:
        send_message(TOKEN, CHAT_ID, f"🚨 BTC crossed ${THRESHOLD}! Current: ${price}")

schedule.every(1).minutes.do(check_price)

while True:
    schedule.run_pending()
    time.sleep(1)
