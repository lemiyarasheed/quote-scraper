# Quote Scraper

A Python script that scrapes quotes from [quotes.toscrape.com](http://quotes.toscrape.com) and saves them to a CSV file.

## Features
- Scrapes quotes, authors, and tags
- Handles multiple pages
- Includes polite delays between requests
- Exports data to CSV

## Requirements
- Python 3.7+
- requests, beautifulsoup4, pandas, lxml

## Usage
1. Install dependencies: `pip install -r requirements.txt`
2. Run: `python scraper.py`
3. Output: `quotes.csv`

## Example Output
| quote | author | tags |
|-------|--------|------|
| “The world...”, | Albert Einstein | “inspirational, life” |

## Future Improvements
- Add command-line arguments for number of pages
- Save to SQLite instead of CSV
- Scrape author bios from author pages