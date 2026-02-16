import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time, random, json, csv
link = "https://minimal.com.ua/ua/product-category/kiltsya/"
headers = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://minimal.com.ua/"
}

responce = requests.get(link).text
soup = BeautifulSoup(responce, 'lxml')
with open("index.html", "w", encoding="utf-8") as file:
    file.write(responce)

with open("index.html", encoding="utf-8") as file:
    index = file.read()
soup = BeautifulSoup(index, 'lxml')
all_card_content = soup.find_all(class_ = 'card__content')
x = 0
data = {}
for card in all_card_content:
    title_card = all_card_content[x].find(class_ = 'product_slider_1__item_title').text.replace(" ", "_")
    subtitle_card = all_card_content[x].find(class_ = 'product_slider_1__item_subtitle').text.replace("\n", "").replace(" ", "").replace(",", ", ")
    price_1_card = all_card_content[x].find(class_ = 'product_slider_1__item_price_1').text.replace(" ", "")
    price_2_card = all_card_content[x].find(class_ = 'product_slider_1__item_price_2').text.replace(" ", "")
    img_url = all_card_content[x].find("img", class_="wp-post-image").get("data-lazy")
    img_response = requests.get(img_url, headers=headers)
    with open(f"data\photo_card\{title_card}.jpg", "wb") as f:
        f.write(img_response.content)
    data[title_card] = {
        "subtitle_card": subtitle_card,
        "price_1_card": price_1_card,
        "price_2_card": price_2_card,
    }
    print(f"Назва вироба - {title_card}\nМатеріал - {subtitle_card}\nЦіна акційна - {price_1_card}\nЦіна звичайна - {price_2_card}\n")
    time.sleep(random.randint(3, 5))

    x += 1
with open("data\cards_data.json", "r", encoding="utf-8") as f:
    data_json = json.load(f)
data_json.update(data)
with open("data\cards_data.json", "w", encoding="utf-8") as f:
    json.dump(data_json, f, ensure_ascii=False, indent=4)

with open("data\cards_data.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f, delimiter=';')
    writer.writerow(["card_name", "promotional_price_card", "standard_price_card", "img_card"])

    for card_name, card_data in data_json.items():
        writer.writerow([
            card_name,
            card_data["subtitle_card"],
            card_data["price_1_card"],
            card_data["price_2_card"],
        ])