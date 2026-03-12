# 📚 Book Price Tracker

A Python web scraper that tracks book prices daily and alerts you when prices drop.

## What it does
- Scrapes book prices from books.toscrape.com
- Saves prices with a date stamp to a CSV file
- Compares today's prices to previous prices
- Alerts you when a price drop is detected

## Tools used
- Python
- BeautifulSoup
- Requests
- Pandas

## How to run it
1. Install dependencies
pip install requests beautifulsoup4 pandas

2. Run the script daily
python tracker.py

## Sample output
🔥 PRICE DROP: A Light in the Attic
   Was: £60.0 → Now: £51.77
