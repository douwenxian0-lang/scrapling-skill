# -*- coding: utf-8 -*-
"""
Scrapling-powered web scraper.
Supports single page scrape, multi-page crawl, structured data extraction.
"""
import json
import sys
import os
import time
import random
from pathlib import Path

try:
    from scrapling import Fetcher
except ImportError:
    print("[ERROR] scrapling not installed. Run: pip install scrapling")
    sys.exit(1)


def scrape_single(url, output_dir="output", css_selectors=None, stealth=True):
    """Scrape a single page and extract data using CSS selectors."""
    fetcher = Fetcher(stealth=stealth)
    print("[INFO] Fetching: %s" % url)
    response = fetcher.get(url)

    if not response or not response.text:
        print("[FAIL] No response from: %s" % url)
        return None

    result = {
        "url": url,
        "status_code": getattr(response, 'status_code', None),
        "title": "",
        "data": {}
    }

    page = response
    if hasattr(page, 'css'):
        title = page.css('title::text').get('')
        result["title"] = (title or '').strip()

        if css_selectors:
            for key, selector in css_selectors.items():
                try:
                    values = page.css(selector).getall()
                    result["data"][key] = values
                except Exception as e:
                    result["data"][key] = "[ERROR] %s" % str(e)
    else:
        result["text"] = response.text[:5000]

    # Save result
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    ts = time.strftime("%Y%m%d_%H%M%S")
    out_file = os.path.join(output_dir, "scrape_%s.json" % ts)
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print("[OK] Saved to: %s" % out_file)
    print("[OK] Title: %s" % result.get("title", "N/A"))
    return result


def scrape_multiple(urls, output_dir="output", css_selectors=None, stealth=True, delay=(1, 3)):
    """Scrape multiple pages sequentially with random delays."""
    Path(output_dir).mkdir(parents=True, exist_ok=True)
    results = []

    for i, url in enumerate(urls, 1):
        print("\n--- [%d/%d] ---" % (i, len(urls)))
        result = scrape_single(url, output_dir=output_dir, css_selectors=css_selectors, stealth=stealth)
        if result:
            results.append(result)

        if i < len(urls):
            d = random.uniform(delay[0], delay[1])
            print("[INFO] Waiting %.1fs..." % d)
            time.sleep(d)

    # Save combined results
    ts = time.strftime("%Y%m%d_%H%M%S")
    out_file = os.path.join(output_dir, "scrape_all_%s.json" % ts)
    with open(out_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

    print("\n[DONE] Total: %d/%d succeeded" % (len(results), len(urls)))
    print("[DONE] Combined: %s" % out_file)
    return results


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python scraper.py <url_or_file> [--output dir] [--stealth]")
        print("  url_or_file: single URL or path to text file with URLs (one per line)")
        print("  --output: output directory (default: output)")
        print("  --stealth: use stealth mode (default: True)")
        sys.exit(1)

    target = sys.argv[1]
    output = "output"
    stealth = True

    for i, arg in enumerate(sys.argv):
        if arg == "--output" and i + 1 < len(sys.argv):
            output = sys.argv[i + 1]
        if arg == "--no-stealth":
            stealth = False

    if target.startswith("http"):
        scrape_single(target, output_dir=output, stealth=stealth)
    elif os.path.isfile(target):
        with open(target, 'r', encoding='utf-8') as f:
            urls = [line.strip() for line in f if line.strip() and not line.startswith('#')]
        scrape_multiple(urls, output_dir=output, stealth=stealth)
    else:
        print("[ERROR] Invalid target: %s" % target)
        sys.exit(1)
