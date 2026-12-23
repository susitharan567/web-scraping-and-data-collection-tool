
from scraper import scrape_books
from export_data import export_data


def main():

    print("=" * 45)
    print("     PYTHON WEB SCRAPING TOOL")
    print("=" * 45)

    print("\nStarting web scraping...")

    try:

        books = scrape_books()

        if not books:
            print("No books found.")
            return

        print(f"\nTotal books collected: {len(books)}")

        for book in books:
            print("\nTitle:", book["Title"])
            print("Price:", book["Price"])
            print("Rating:", book["Rating"])

        export_data(books)

    except Exception as error:

        print("Something went wrong:", error)


if __name__ == "__main__":
    main()
