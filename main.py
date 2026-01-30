from flask import Flask, request
import requests
import os

app = Flask(__name__)

BOT_TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    msg = f"""📢 TÍN HIỆU
Coin: {data.get("ticker")}
Khung: {data.get("tf")}
Giá: {data.get("price")}
Tín hiệu: {data.get("side")}
"""

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, json={
        "chat_id": CHAT_ID,
        "text": msg
    })

    return "ok"

app.run(host="0.0.0.0", port=10000)
