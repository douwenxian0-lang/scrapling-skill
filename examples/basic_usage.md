# Scrapling Skill Examples

## Example 1: Scrape a single page

```python
from scrapling import Fetcher

fetcher = Fetcher(stealth=True)
response = fetcher.get('https://example.com')

# Get page title
title = response.css('title::text').get()
print(f"Title: {title}")

# Get all links
links = response.css('a::attr(href)').getall()
print(f"Found {len(links)} links")
```

## Example 2: Scrape with CSS selectors

```python
from scrapling import Fetcher

fetcher = Fetcher(stealth=True)
response = fetcher.get('https://news-site.com')

# Extract article titles
articles = response.css('h2.article-title::text').getall()
for title in articles:
    print(title)
```

## Example 3: Using the scraper script

```bash
# Single URL
python src/scraper.py https://example.com --output output

# Multiple URLs from file
python src/scraper.py urls.txt --output output

# Without stealth mode
python src/scraper.py https://example.com --no-stealth
```

## Example 4: Batch scrape with delays

```python
import time, random
from scrapling import Fetcher

fetcher = Fetcher(stealth=True)
urls = [
    'https://example.com/page1',
    'https://example.com/page2',
    'https://example.com/page3',
]

for url in urls:
    response = fetcher.get(url)
    title = response.css('title::text').get()
    print(f"{url} -> {title}")
    time.sleep(random.uniform(1, 3))
```
