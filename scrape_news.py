#!/usr/bin/env python3
"""Collect headlines and links from a news page and save them to a CSV file.

Usage:
    python scrape_news.py https://example.com/news --selector "h2 a" --out headlines.csv

Check the website's terms of use and robots.txt before scraping, and keep the request rate low.
"""
import argparse
import csv
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; news-scraper-learning-project)"}


def extract_headlines(html, base_url, selector):
    """Return a list of (title, absolute_url) for every element matching the CSS selector."""
    soup = BeautifulSoup(html, "html.parser")
    seen, results = set(), []
    for element in soup.select(selector):
        title = element.get_text(strip=True)
        href = element.get("href")
        if not title or not href:
            continue
        url = urljoin(base_url, href)
        if url not in seen:
            seen.add(url)
            results.append((title, url))
    return results


def fetch(url):
    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()
    return response.text


def save_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["title", "url"])
        writer.writerows(rows)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("url")
    parser.add_argument("--selector", default="h2 a", help="CSS selector for the headline links (default: 'h2 a')")
    parser.add_argument("--out", default="headlines.csv")
    args = parser.parse_args()
    rows = extract_headlines(fetch(args.url), args.url, args.selector)
    save_csv(rows, args.out)
    print(f"Saved {len(rows)} headline(s) to {args.out}")


if __name__ == "__main__":
    main()
