# Web Scraping and Data Collection Tool

A Python tool that scrapes book information from [Books to Scrape](https://books.toscrape.com/) and exports the collected data to CSV and Excel formats.

## Features

- Scrapes book title, price, availability, rating, and product URL
- Sends a descriptive User-Agent header and sets a request timeout
- Displays the collected book details in the terminal
- Exports results to both CSV and Excel
- Creates the `output` directory automatically

## Project Structure

```text
web-scraping-tool/
├── main.py          # Application entry point
├── scraper.py       # Web scraping logic
├── export_data.py   # CSV and Excel export logic
├── requirements.txt # Python dependencies
└── output/
    ├── books.csv    # Exported CSV data
    └── books.xlsx   # Exported Excel data
```

## Requirements

- Python 3.8 or newer
- Internet access

## Installation

1. Clone or download this project.

2. Open a terminal in the project directory.

3. Create and activate a virtual environment:

   **Windows**

   ```powershell
   cd web-scraping-tool
   python -m venv venv
   .\venv\Scripts\Activate.ps1
   ```

   **macOS/Linux**

   ```bash
   cd web-scraping-tool
   python3 -m venv venv
   source venv/bin/activate
   ```

4. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the application from the `web-scraping-tool` directory:

```bash
py -3 main.py
```

On Windows, you can also run:

```bat
run.bat
```

The program prints the number of collected books and basic book information, then creates:

- `output/books.csv`
- `output/books.xlsx`

## Scraped Fields

| Field | Description |
| --- | --- |
| Title | Name of the book |
| Price | Listed price |
| Availability | Stock availability |
| Rating | Star rating (One, Two, Three, Four, or Five) |
| URL | Full link to the book page |

## Individual Modules

You can test the scraper module directly:

```bash
python scraper.py
```

## Dependencies

- [Requests](https://requests.readthedocs.io/) - HTTP requests
- [Beautiful Soup](https://www.crummy.com/software/BeautifulSoup/bs4/doc/) - HTML parsing
- [pandas](https://pandas.pydata.org/) - DataFrame creation and CSV/Excel export
- [openpyxl](https://openpyxl.readthedocs.io/) - Excel file support

## Notes

- The current scraper reads the first page of Books to Scrape.
- The target website is provided for learning and web scraping practice.
- Internet access is required when running the scraper.
