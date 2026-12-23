
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin


BASE_URL = "https://books.toscrape.com/"


def scrape_books():

    books_data = []

    response = requests.get(
        BASE_URL,
        timeout=15,
        headers={"User-Agent": "Mozilla/5.0 (compatible; LearningScraper/1.0)"}
    )

    response.raise_for_status()
    response.encoding = "utf-8"

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.select("article.product_pod")

    for book in books:

        title = book.h3.a["title"]

        price = book.select_one(".price_color").text.strip()

        availability = book.select_one(
            ".availability"
        ).get_text(strip=True)

        rating = book.select_one("p.star-rating")["class"][1]

        relative_url = book.h3.a["href"]
        product_url = urljoin(BASE_URL, relative_url)

        book_info = {
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating,
            "URL": product_url
        }

        books_data.append(book_info)

    return books_data


if __name__ == "__main__":

    data = scrape_books()

    for book in data:
        print(book)
