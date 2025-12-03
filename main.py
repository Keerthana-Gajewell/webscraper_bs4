from scraper.fetcher import fetch_page
from scraper.parser import parse_quotes_from_page
from scraper.exporter import save_to_csv, save_to_json
from scraper.db_mysql import save_to_mysql
from scraper.db_mongo import save_to_mongo
from config import settings
import time

def run_scraper(max_pages=None, delay=1.0, save_mysql=False, save_mongo=False):
    all_data = []
    page = 1
    while True:
        url = f"{settings.BASE_URL}/page/{page}/"
        print(f"Fetching {url}")
        html = fetch_page(url)
        if settings.SAVE_RAW_HTML:
            from scraper.utils import save_raw_html
            save_raw_html(html, page)
        page_data = parse_quotes_from_page(html)
        if not page_data:
            print('No more quotes found, stopping.')
            break
        all_data.extend(page_data)
        page += 1
        if max_pages and page > max_pages:
            break
        time.sleep(delay)

    print(f"Collected {len(all_data)} items")
    save_to_csv(all_data, settings.OUTPUT_CSV)
    save_to_json(all_data, settings.OUTPUT_JSON)

    if save_mysql:
        save_to_mysql(all_data)
    if save_mongo:
        save_to_mongo(all_data)

if __name__ == '__main__':
    # Example: scrape first 3 pages and save to MongoDB as well
    run_scraper(max_pages=3, delay=1.0, save_mysql=False, save_mongo=False)
