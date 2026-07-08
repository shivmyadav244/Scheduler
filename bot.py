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
    response = requests.post(
        API_URL,
        data={
            "chat_id": CHAT_ID,
            "text": text
        }
    )
    print("Telegram Response:", response.text)

# UTC → IST
now = datetime.utcnow()

hour = now.hour + 5
minute = now.minute + 30

if minute >= 60:
    minute -= 60
    hour += 1

if hour >= 24:
    hour -= 24

print(f"Current IST Time: {hour:02d}:{minute:02d}")

# ---------------- TEMP TEST ----------------
# Remove this block after testing.
if 19 <= hour <= 22:
    if minute % 5 == 0:
        send(
            f"🧪 GitHub Test\n"
            f"Bot is running correctly.\n"
            f"Time: {hour:02d}:{minute:02d} IST"
        )
# -------------------------------------------

# Start notification
if hour == 7 and minute == 39:
    send("🤖 Scheduler Started.\nCommands will begin at 7:40 AM IST.")

# Scheduled commands
if (hour == 7 and minute >= 40) or (hour == 8 and minute <= 30):

    elapsed = (hour * 60 + minute) - (7 * 60 + 40)

    if elapsed % 2 == 0:
        index = elapsed // 2

        if 0 <= index < len(commands):
            send(commands[index])

# Finish notification
if hour == 8 and minute == 31:
    send("✅ Today's scheduled commands have finished.")

# -------- FORCE TEST MESSAGE --------
# Delete these two lines after confirming the bot works.
send("✅ GitHub Actions test successful!\nIf you receive this, the bot can send messages to this Telegram group.")
# -----------------------------------
