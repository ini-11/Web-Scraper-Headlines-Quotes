"""
Web Scraper for Headlines & Quotes
Source: https://quotes.toscrape.com/
Purpose: Collect publicly available practice quotes, authors and tags.
"""

import json
import time
from collections import Counter
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://quotes.toscrape.com/"
HEADERS = {
    "User-Agent": "Iniyasri-StudentLearningScraper/1.0 (educational project)"
}
TIMEOUT = 10
REQUEST_DELAY = 1


def get_page(url):
    """Download one page and return its HTML."""
    response = requests.get(
        url,
        headers=HEADERS,
        timeout=TIMEOUT
    )
    response.raise_for_status()
    return response.text


def scrape_quotes():
    """Collect quotes from all available pages."""
    url = BASE_URL
    all_quotes = []

    while url:
        print(f"Fetching: {url}")

        html = get_page(url)
        soup = BeautifulSoup(html, "html.parser")

        quote_cards = soup.select("div.quote")

        for card in quote_cards:
            text_element = card.select_one("span.text")
            author_element = card.select_one("small.author")

            # Skip incomplete cards safely.
            if text_element is None or author_element is None:
                continue

            tags = [
                tag.get_text(strip=True)
                for tag in card.select("a.tag")
            ]

            all_quotes.append({
                "text": text_element.get_text(strip=True),
                "author": author_element.get_text(strip=True),
                "tags": tags
            })

        next_link = soup.select_one("li.next a")

        if next_link:
            url = urljoin(url, next_link.get("href", ""))
            time.sleep(REQUEST_DELAY)
        else:
            url = None

    return all_quotes


def save_json(quotes):
    """Save collected data in JSON format."""
    with open("quotes.json", "w", encoding="utf-8") as file:
        json.dump(quotes, file, indent=2, ensure_ascii=False)


def save_text(quotes):
    """Save collected data in a readable text file."""
    with open("quotes.txt", "w", encoding="utf-8") as file:
        for number, quote in enumerate(quotes, start=1):
            file.write(f"{number}. {quote['text']}\n")
            file.write(f"   Author: {quote['author']}\n")
            file.write(f"   Tags: {', '.join(quote['tags'])}\n\n")


def print_summary(quotes):
    """Display basic statistics about the scraped data."""
    print("\n---------- SCRAPING SUMMARY ----------")
    print(f"Total quotes collected: {len(quotes)}")

    if not quotes:
        print("No quotes were collected.")
        return

    author_counts = Counter(q["author"] for q in quotes)
    tag_counts = Counter(
        tag for quote in quotes for tag in quote["tags"]
    )

    most_quoted_author, author_total = author_counts.most_common(1)[0]
    print(f"Most quoted author: {most_quoted_author} ({author_total})")

    if tag_counts:
        common_tag, tag_total = tag_counts.most_common(1)[0]
        print(f"Most common tag: {common_tag} ({tag_total})")
    else:
        print("No tags were found.")

    print("--------------------------------------")


def main():
    try:
        quotes = scrape_quotes()

        if not quotes:
            print("No quote data found. The website structure may have changed.")
            return

        save_json(quotes)
        save_text(quotes)
        print_summary(quotes)

        print("\nFiles created successfully:")
        print("- quotes.json")
        print("- quotes.txt")

    except requests.exceptions.Timeout:
        print("Error: The website took too long to respond. Try again later.")
    except requests.exceptions.HTTPError as error:
        print(f"HTTP error: {error}")
    except requests.exceptions.RequestException as error:
        print(f"Network error: {error}")
    except OSError as error:
        print(f"File error: {error}")


if __name__ == "__main__":
    main()
