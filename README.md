# Python News Scraper

Collect headlines and links from a news page into a CSV file with requests and BeautifulSoup.

## Features
- Pass any page URL and a CSS selector for the headline links
- Turns relative links into absolute URLs and removes duplicates
- Saves title and url columns to a CSV file

## How to run
Needs Python 3.8+.

~~~
pip install -r requirements.txt
python scrape_news.py https://example.com/news --selector "h2 a" --out headlines.csv
~~~

Use your browser's "Inspect" tool to find the right selector for the site you are reading.

## Responsible use
Check the website's terms of use and robots.txt before scraping, and keep the request rate low. This is a learning project: it was tested against a local test page, and real sites may need a different selector or block automated requests.
