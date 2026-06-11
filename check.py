print("testi toimii")
import requests
from bs4 import BeautifulSoup
import os
import re

URL = "https://kauppa.kierratyskeskus.fi/viihde-ja-elektroniikka/musiikki-ja-elokuvat/c/182/?page=1&f%5Bcross_categories%5D%5B%5D=18204&f%5Bcross_categories%5D%5B%5D=18203"

BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def get_product_count():
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(URL, headers=headers)
    soup = BeautifulSoup(r.text, "html.parser")

    text = soup.get_text()
    match = re.search(r'(\d+)\s+tuotetta', text)

    if match:
        return int(match.group(1))
    return None

def send_telegram(msg):
    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": CHAT_ID, "text": msg})

def main():
    current = get_product_count()

    if current is None:
        print("Ei löytynyt määrää")
        return

    try:
        with open("last_count.txt", "r") as f:
            last = int(f.read().strip())
    except:
        last = current

    print(f"Nykyinen: {current}, Edellinen: {last}")

    if current > last:
        send_telegram(f"🆕 Uusia tuotteita!\n{last} → {current}")

    with open("last_count.txt", "w") as f:
        f.write(str(current))

if __name__ == "__main__":
    main()
