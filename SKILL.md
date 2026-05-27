# Scrapling Skill

## Description
Web scraping skill using the Scrapling framework (54k+ stars). Provides adaptive web scraping with anti-bot bypass, Cloudflare Turnstile bypass, and automatic element relocation when sites change.

## When to Use
- Scraping data from websites with anti-bot protection
- Need to bypass Cloudflare Turnstile
- Scraping sites that frequently change their HTML structure
- Large-scale crawling with session management
- Extracting structured data from web pages

## Installation

Scrapling is already installed via `pip install scrapling`.

Check installation:
```bash
python -c "import scrapling; print(scrapling.__version__)"
```

## Core Features

### 1. Adaptive Parsing
Scrapling's parser learns from website changes and automatically relocates elements when pages update.

### 2. Fetcher with Anti-Bot Bypass
Built-in fetchers that bypass Cloudflare Turnstile and other anti-automation measures.

### 3. Spider Framework
Scale to concurrent, multi-session crawling with pause/resume and automatic proxy rotation.

## Usage Examples

### Basic Page Fetch
```python
from scrapling import Fetcher

fetcher = Fetcher()
response = fetcher.get('https://example.com')
print(response.text)
```

### Extract Structured Data
```python
from scrapling import Fetcher, Page

fetcher = Fetcher()
response = fetcher.get('https://news-site.com')

page = Page(response)
title = page.css('h1::text').get()
links = page.css('a::attr(href)').getall()
```

### Cloudflare Bypass
```python
from scrapling import Fetcher

# Use StealthFetcher to bypass anti-bot
fetcher = Fetcher(stealth=True)
response = fetcher.get('https://protected-site.com')
```

## Python Scripts

### src/scraper.py
Main scraping script with common patterns:
- Single page scrape
- Multi-page crawl
- Structured data extraction
- Cloudflare bypass

### src/spider.py
Large-scale crawling with:
- Concurrent sessions
- Automatic proxy rotation
- Pause/resume support

## Output Format

Scraped data is saved as:
- JSON (default): `output/scrape_YYYYMMDD_HHMMSS.json`
- CSV: `output/scrape_YYYYMMDD_HHMMSS.csv`
- Markdown: `output/scrape_YYYYMMDD_HHMMSS.md`

## Notes

- Windows users: Use `curl.exe` instead of `curl` (PowerShell alias for Invoke-WebRequest)
- For Cloudflare-protected sites, use `stealth=True` in Fetcher
- Respect robots.txt and rate limits
- For large crawls, use Spider framework with proxy rotation

## Troubleshooting

**ImportError: No module named 'scrapling'**
```bash
pip install scrapling
```

**Cloudflare bypass not working**
- Update scrapling: `pip install -U scrapling`
- Use `Fetcher(stealth=True, browser='chrome')`

**Rate limited**
- Add delays: `time.sleep(random.uniform(1, 3))`
- Use proxy rotation with Spider framework
