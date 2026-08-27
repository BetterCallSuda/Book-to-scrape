import requests
from bs4 import BeautifulSoup
import csv


url = "https://books.toscrape.com/"

response = requests.get(url)

soup = BeautifulSoup(response.text, "html.parser")


books = []


for book in soup.select("article.product_pod"):

    title = book.h3.a["title"]

    price = book.select_one(".price_color").text.strip()

    availability = book.select_one(".availability").text.strip()

    rating = book.select_one("p.star-rating")["class"][1]

    link = book.h3.a["href"]

    books.append([
        title,
        rating,
        price,
        availability,
        link
    ])


# Save to CSV

with open("books.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow([
        "Title",
        "Rating",
        "Price",
        "Availability",
        "URL"
    ])

    writer.writerows(books)


print(f"Scraped {len(books)} books.")
print("Data saved to books.csv")