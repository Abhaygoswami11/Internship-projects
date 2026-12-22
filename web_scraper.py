import argparse
import sys



try:
    import requests  # type: ignore
except ImportError:
    print("Missing dependency: requests. Install with `py -3 -m pip install requests`.")
    sys.exit(1)

try:
    from bs4 import BeautifulSoup
except ImportError:
    print("Missing dependency: beautifulsoup4. Install with `py -3 -m pip install beautifulsoup4`.")
    sys.exit(1)


def fetch_page(url: str, timeout: int = 10) -> str:
    """Download the page HTML for the given URL."""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        )
    }
    response = requests.get(url, headers=headers, timeout=timeout)
    response.raise_for_status()
    return response.text


def extract_texts(html: str, selector: str) -> list[str]:
    """Extract visible text from elements matched by a CSS selector."""
    soup = BeautifulSoup(html, "html.parser")
    elements = soup.select(selector)
    return [element.get_text(strip=True) for element in elements if element.get_text(strip=True)]


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Simple web scraper for extracting text from page elements."
    )
    parser.add_argument("url", help="The URL of the page to scrape.")
    parser.add_argument(
        "selector",
        help="CSS selector for the elements to extract, e.g. 'h2', '.headline', '.price'.",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=0,
        help="Optional maximum number of items to print (0 = all).",
    )
    args = parser.parse_args()

    try:
        html = fetch_page(args.url)
        items = extract_texts(html, args.selector)

        if not items:
            print("No matching items found. Check the URL and CSS selector.")
            sys.exit(1)

        if args.limit > 0:
            items = items[: args.limit]

        for index, item in enumerate(items, start=1):
            print(f"{index}. {item}")
    except requests.exceptions.RequestException as error:
        print(f"Error fetching URL: {error}")
        sys.exit(1)


if __name__ == "__main__":
    main()
