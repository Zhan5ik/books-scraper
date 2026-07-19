import requests
import re
from bs4 import BeautifulSoup
from urllib.parse import urljoin



BASE_URL = "https://books.toscrape.com/"


def scrape_page(url):
    response = requests.get(url)

    if response.status_code != 200:
        print(f"Failed to fetch {url}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    books = []

    book_cards = soup.select("article.product_pod")

    for book in book_cards:
        title = book.h3.a["title"]

        price = book.select_one(".price_color").text.strip()
        price = price.replace("Â", "")

        rating = book.p["class"][1]

        link = urljoin(BASE_URL, book.h3.a["href"])

        books.append({
            "title": title,
            "price": price,
            "rating": rating,
            "link": link
        })

    return books


def scrape_all_books(max_pages=None):
    all_books = []

    page = 1

    while True:

        if max_pages and page > max_pages:
            break

        url = f"{BASE_URL}catalogue/page-{page}.html"

        print(f"Scraping page {page}")

        books = scrape_page(url)

        if not books:
            break

        all_books.extend(books)

        page += 1

    return all_books