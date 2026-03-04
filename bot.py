import requests
from bs4 import BeautifulSoup
import time

DISCORD_WEBHOOK = "https://discord.com/api/webhooks/rhUwqedDYF3C9PA4ZLYnQGWmRVHZ66oA2y"
SEARCH_URL = "https://www.olx.pl/oferty/q-iphone/"
MAX_PRICE = 1500
CHECK_INTERVAL = 300

seen_links = set()

def send_to_discord(message):
    requests.post(DISCORD_WEBHOOK, json={"content": message})

def check_olx():
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(SEARCH_URL, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    for offer in soup.find_all("div", {"data-cy": "l-card"}):
        title_tag = offer.find("h6")
        price_tag = offer.find("p", {"data-testid": "ad-price"})
        link_tag = offer.find("a")

        if not title_tag or not price_tag or not link_tag:
            continue

        title = title_tag.text.strip()
        price_text = price_tag.text.replace("zł", "").replace(" ", "")

        try:
            price = int(price_text)
        except:
            continue

        link = link_tag["href"]

        if price <= MAX_PRICE and link not in seen_links:
            message = f"NOWA OKAZJA\n{title}\n{price} zł\n{link}"
            send_to_discord(message)
            seen_links.add(link)

def main():
    while True:
        try:
            check_olx()
            time.sleep(CHECK_INTERVAL)
        except Exception as e:
            print("Błąd:", e)
            time.sleep(60)

if __name__ == "__main__":
    main()