import os
import requests
from datetime import datetime

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

if not BOT_TOKEN:
    raise Exception("BOT_TOKEN secret is missing!")

if not CHAT_ID:
    raise Exception("CHAT_ID secret is missing!")

API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

commands = [
    "/like ind 2619740754",
    "/like ind 2703986942",
    "/like ind 2253444171",
    "/like ind 8603368156",
    "/like ind 6860692488",
    "/like ind 10416512354",
    "/like ind 9558541361",
    "/like ind 3800220722",
    "/like ind 4653689931",
    "/like ind 2200267806",
    "/like ind 3624247948",
    "/like ind 9354900651",
    "/like ind 3598293275",
    "/like ind 6649015353",
    "/like ind 12960580251"
]

def send(text):
    response = requests.post(
        API_URL,
        data={
            "chat_id": CHAT_ID,
            "text": text
        }
    )
    print("Telegram Response:", response.text)

# Current UTC time
now = datetime.utcnow()

# Convert UTC to IST
hour = now.hour + 5
minute = now.minute + 30

if minute >= 60:
    minute -= 60
    hour += 1

if hour >= 24:
    hour -= 24

print(f"Current IST Time: {hour:02d}:{minute:02d}")

# ================= START MESSAGE =================
if hour == 7 and minute == 39:
    send("🤖 Scheduler Started!\nRound 1 starts at 7:40 AM.\nRound 2 starts at 8:00 AM.")

# ================= ROUND 1 =================
# 7:40 AM → 7:54 AM
if hour == 7 and 40 <= minute <= 54:
    index = minute - 40
    send(commands[index])

# ================= ROUND 2 =================
# 8:00 AM → 8:14 AM
if hour == 8 and 0 <= minute <= 14:
    index = minute
    send(commands[index])

# ================= FINISH MESSAGE =================
if hour == 8 and minute == 30:
    send("✅ Today's scheduled commands have finished.")
