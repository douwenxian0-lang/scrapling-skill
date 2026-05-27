# Scrapling Skill

Adaptive web scraping framework with anti-bot bypass (Cloudflare Turnstile, etc.). Based on [D4Vinci/Scrapling](https://github.com/D4Vinci/Scrapling) (54k+ stars).

## Features

- Anti-bot bypass (Cloudflare Turnstile, etc.)
- Adaptive parser that auto-relocates elements when sites change
- Stealth fetcher with browser automation
- Large-scale Spider framework with proxy rotation

## Installation

```bash
pip install scrapling
```

## Quick Start

```python
from scrapling import Fetcher

fetcher = Fetcher(stealth=True)
response = fetcher.get('https://example.com')
print(response.css('title::text').get())
```

## Structure

- `SKILL.md` - Skill definition
- `src/scraper.py` - Main scraping script (single/multi page)
- `examples/` - Usage examples

## Usage

```bash
# Single URL
python src/scraper.py https://example.com --output output

# Multiple URLs from file
python src/scraper.py urls.txt --output output
```
