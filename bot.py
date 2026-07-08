import os
import requests
from datetime import datetime

BOT_TOKEN = os.getenv("BOT_TOKEN")
CHAT_ID = os.getenv("CHAT_ID")

if not BOT_TOKEN or not CHAT_ID:
    raise Exception("BOT_TOKEN or CHAT_ID secret is missing.")

API_URL = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"

commands = [
    "/like ind 6860692488",
    "/like ind 2703986942",
    "/like ind 2253444171",
    "/like ind 8603368156",
    "/like ind 2619740754",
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
    r = requests.post(API_URL, data={
        "chat_id": CHAT_ID,
        "text": text
    })
    print(r.text)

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

# ---------- TEMPORARY TEST (REMOVE AFTER TODAY) ----------
if 19 <= hour < 22:
    if minute % 5 == 0:
        send(f"🧪 GitHub Test\nBot is running.\nTime: {hour:02d}:{minute:02d} IST")
# ---------------------------------------------------------

# Start message
if hour == 7 and minute == 39:
    send("🤖 Scheduler Started.\nToday's commands will begin at 7:40 AM IST.")

# Send commands every 2 minutes
if (hour == 7 and minute >= 40) or (hour == 8 and minute <= 30):

    elapsed = (hour * 60 + minute) - (7 * 60 + 40)

    if elapsed % 2 == 0:
        index = elapsed // 2

        if index < len(commands):
            send(commands[index])

# Finish message
if hour == 8 and minute == 31:
    send("✅ Today's scheduled commands have finished.")
