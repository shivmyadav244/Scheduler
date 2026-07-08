import requests
import schedule
import time

BOT_TOKEN = "8921721960:AAGy7_rH1bsQGLNXdo5W_UehkPClwc2vNIQ"
CHAT_ID = "8675736113"

def send_message(text):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={
        "chat_id": CHAT_ID,
        "text": text
    })

# Daily schedule
schedule.every().day.at("07:40").do(send_message, "🌞 Good morning everyone!")

schedule.every().day.at("8:10").do(send_message, "🍽️ Lunch time! Hope you're having a great day.")

schedule.every().day.at("8:30").do(send_message, "🌆 Good evening, everyone!")

schedule.every().day.at("20:45").do(send_message, "/like ind 2436459102")

print("Bot scheduler started...")

while True:
    schedule.run_pending()
    time.sleep(30)