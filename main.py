import sys
from crawl import get_html, crawl_page


def main():
    args = sys.argv
    if len(args) < 2:
        print("no website provided")
        sys.exit(1)
    if len(args) > 2:
        print("too many arguments provided")
        sys.exit(1)

    base_url = args[1]

    # print(f"starting crawl of: {base_url}...")

    try:
        html = get_html(base_url)
    except Exception as e:
        print(f"Error fetching HTML from {base_url}: {e}", file=sys.stderr)
        sys.exit(1)

    print(html)


    page_data = crawl_page(base_url)

    print(f"Found {len(page_data)} pages:")
    for page in page_data.values():
        print(f"- {page['url']}: {len(page['outgoing_links'])} outgoing links")

    sys.exit(0)


if __name__ == "__main__":
    main()
