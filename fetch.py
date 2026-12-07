import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import os
from urllib.parse import urlparse, unquote

BASE_URL = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0"}
NUM_PAGES = 3


# Fetch webpage
def fetch_page(url):
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)

        if response.status_code == 200:
            return response.text
        else:
            print(f"Failed to fetch {url}")
            return None

    except requests.RequestException as err:
        print(f"Error fetching page {url}: {err}")
        return None


# Extract book details
def parse_books(html_content, page_url):
    books = []

    soup = BeautifulSoup(html_content, "lxml")

    for book in soup.select("article.product_pod"):

        title = book.h3.a["title"]

        price = book.select_one(".price_color").get_text(strip=True)
        price = float(price.replace("Â£", "").replace("£", ""))

        image = book.select_one("img")["src"]
        image_url = requests.compat.urljoin(page_url, image)

        books.append({
            "title": title,
            "price": price,
            "image": image_url
        })

    return books


# Filter books according to price
def filter_books(books, max_price=20):
    cheap_books = [b for b in books if b["price"] < max_price]
    return cheap_books


# Download book images
def download_img(image_url, dest_folder):

    os.makedirs(dest_folder, exist_ok=True)

    file_name = os.path.join(
        dest_folder,
        os.path.basename(unquote(urlparse(image_url).path))
    )

    try:
        response = requests.get(
            image_url,
            headers=HEADERS,
            stream=True,
            timeout=10
        )

        response.raise_for_status()

        with open(file_name, "wb") as fh:

            for chunk in response.iter_content(chunk_size=1024):

                if chunk:
                    fh.write(chunk)

        print(f"Image downloaded: {file_name}")

    except requests.RequestException as err:
        print(f"Error downloading image: {err}")


if __name__ == "__main__":

    all_books = []

    # Scrape multiple pages
    for page in range(1, NUM_PAGES + 1):

        full_url = BASE_URL + f"catalogue/page-{page}.html"

        html_content = fetch_page(full_url)

        if html_content:

            books = parse_books(html_content, full_url)

            all_books.extend(books)

            print(f"Successfully scraped page {page}")

            time.sleep(1)

        else:
            print(f"ERROR: Failed to fetch page {page}")
            continue

    print(f"\nTotal books scraped: {len(all_books)}")

    # Filter books under £14
    filtered_books = filter_books(all_books, max_price=14)

    print("\nNo. of books less than £14:", len(filtered_books))

    # Download images of filtered books
    for book in filtered_books:

        download_img(book["image"], "book_images")

        time.sleep(0.5)

    # Store all scraped data in DataFrame
    df = pd.DataFrame(all_books)

    # Export data to CSV
    df.to_csv("books.csv", index=False)

    print("\nData successfully saved to books.csv")