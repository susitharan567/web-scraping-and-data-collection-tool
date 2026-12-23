
import pandas as pd
import os


def export_data(data):

    os.makedirs("output", exist_ok=True)

    df = pd.DataFrame(data)
    df = df.fillna({
        "Title":"unknown",
        "Price": "N/A",
        "Availability": "unknown",
        "Rating": "Not Rated",
        "URL": ""
    })
    # Export CSV
    df.to_csv(
        "output/books.csv",
        index=False,
        encoding="utf-8"
    )

    # Export Excel
    df.to_excel(
        "output/books.xlsx",
        index=False
    )

    print("\nData exported successfully!")
    print("CSV: output/books.csv")
    print("Excel: output/books.xlsx")
