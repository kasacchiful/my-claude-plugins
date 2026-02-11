#!/usr/bin/env -S uv run
# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "shot-scraper",
# ]
# ///
"""
Fetch rendered text content from a JavaScript-heavy SPA using shot-scraper.
Usage: uv run fetch_spa.py <URL> [--wait <ms>] [--selector <css>]
"""
import argparse
import subprocess
import sys
import shutil


def ensure_playwright_browsers():
    """Install Playwright browsers if not already installed."""
    result = subprocess.run(
        ["shot-scraper", "install"],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        print(f"Warning: Failed to install browsers: {result.stderr}", file=sys.stderr)


def main():
    parser = argparse.ArgumentParser(description="Fetch rendered SPA content")
    parser.add_argument("url", help="URL to fetch")
    parser.add_argument("--wait", type=int, default=3000, help="Wait time in ms for JS to render (default: 3000)")
    parser.add_argument("--selector", type=str, default=None, help="CSS selector to extract specific element")
    parser.add_argument("--auth", type=str, default=None, help="Path to auth.json file for authenticated sites")
    args = parser.parse_args()

    ensure_playwright_browsers()

    # Use shot-scraper javascript to extract rendered text.
    # shot-scraper javascript does not support --wait, so we embed
    # the wait inside an async JavaScript expression instead.
    selector = args.selector if args.selector else "body"
    js_expression = """
    async () => {
        await new Promise(r => setTimeout(r, %d));

        // Remove script, style, nav, footer elements for cleaner output
        const remove = document.querySelectorAll('script, style, noscript, nav, footer, header');
        remove.forEach(el => el.remove());

        const target = document.querySelector('%s') || document.body;
        return target.innerText;
    }
    """ % (args.wait, selector)

    cmd = [
        "shot-scraper", "javascript",
        args.url,
        js_expression,
        "--raw",
    ]

    if args.auth:
        cmd.extend(["-a", args.auth])

    result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)

    if result.returncode != 0:
        print(f"Error fetching URL: {result.stderr}", file=sys.stderr)
        sys.exit(1)

    content = result.stdout.strip()
    if not content:
        print("Warning: No text content extracted. The page may require authentication or more wait time.", file=sys.stderr)
        sys.exit(1)

    print(content)


if __name__ == "__main__":
    main()
