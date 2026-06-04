import csv
import requests
from bs4 import BeautifulSoup

# Step 1: Define the URL of the sandbox real estate site for scraping practice
URL = "https://webscraper.io/test-sites/e-commerce/allinone/computers/laptops"


def scrape_properties():
    # Step 2: Send an HTTP GET request to the website
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    response = requests.get(URL, headers=headers)

    # Check if the website responded successfully
    if response.status_code != 200:
        print(f"Failed to retrieve data. Status code: {response.status_code}")
        return

    # Step 3: Parse the HTML content using BeautifulSoup
    soup = BeautifulSoup(response.content, "html.parser")

    # Step 4: Find all elements containing item data (simulating property/item cards)
    items = soup.find_all("div", class_="product-wrapper")

    # Step 5: Prepare a list to hold our extracted dictionaries
    extracted_data = []

    for item in items:
        try:
            # Extract specific structural elements from the HTML
            title = item.find("a", class_="title").text.strip()
            price_text = item.find("h4", class_="price").text.strip()
            description = item.find("p", class_="description").text.strip()
            reviews_count = (
                item.find("p", class_="review-count").text.strip().split()[0]
            )

            # Clean and format the data types right away
            # Simulating real estate cleaning by removing currency symbols
            price_cleaned = float(price_text.replace("$", "").replace(",", ""))

            # Append the structured data to our list
            extracted_data.append(
                {
                    "Title": title,
                    "Price_USD": price_cleaned,
                    "Description": description,
                    "Reviews": int(reviews_count),
                }
            )
        except Exception as e:
            # Skip any item that has missing or broken fields safely
            continue

    # Step 6: Save the extracted dataset into a clean CSV file
    csv_file = "laptop_data.csv"
    csv_columns = ["Title", "Price_USD", "Description", "Reviews"]

    try:
        with open(csv_file, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=csv_columns)
            writer.writeheader()
            for data in extracted_data:
                writer.writerow(data)
        print(f"Success! Saved {len(extracted_data)} items to {csv_file}")
    except IOError:
        print("I/O error occurred while writing the CSV file.")


# Execute the scraper function
if __name__ == "__main__":
    scrape_properties()