import requests
from bs4 import BeautifulSoup
from exporter import save_json, save_csv

url = input("Enter URL: ")
tag = input("Enter HTML tag to scrape: ")

response = requests.get(url)

if response.status_code == 200:

    soup = BeautifulSoup(
        response.text,
        "html.parser"
    )

    elements = soup.find_all(tag)

    data = []

    for element in elements:

        title = element.h3.a["title"]

        price = element.find(
            "p",
            class_="price_color"
        ).text

        availability = element.find(
            "p",
            class_="instock availability"
        ).text.strip()

        data.append({
            "title": title,
            "price": price,
            "availability": availability
        })

    save_json(data)
    save_csv(data) 
    print(f"{len(data)} items saved.")

else:
    print("Failed to access website.")