import json
import os
import sys
from pathlib import Path

from apify_client import ApifyClient
from dotenv import load_dotenv

import logger

BASE_DIR = Path(__file__).resolve().parent
POST_NUM = 2
PAGES_FILE = BASE_DIR / 'private' / 'pages.txt'
OUTPUT_FILE = BASE_DIR / 'data' / 'scraped_posts.json'


def load_existing(path):
    if not path.exists():
        return []
    with open(path, encoding='utf-8') as file:
        return json.load(file)


def main():
    load_dotenv(BASE_DIR / '.env')
    api_token = os.getenv('API_TOKEN')
    if not api_token:
        sys.exit('Thiếu API_TOKEN trong file .env')

    with open(PAGES_FILE, encoding='utf-8') as file:
        page_list = [line.strip() for line in file if line.strip()]

    client = ApifyClient(api_token)
    run_input = {
        'startUrls': [{'url': url} for url in page_list],
        'resultsLimit': POST_NUM,
    }
    run = client.actor('apify/facebook-posts-scraper').call(run_input=run_input)

    dataset_id = run['defaultDatasetId']
    try:
        posts = list(client.dataset(dataset_id).iterate_items())
    finally:
        client.dataset(dataset_id).delete()

    # Bài đã có (trùng postId) -> bỏ qua; trang lỗi -> chỉ ghi log
    existing = load_existing(OUTPUT_FILE)
    known_ids = {p['postId'] for p in existing if p.get('postId')}
    new_posts = []
    for post in posts:
        post_id = post.get('postId')
        if not post_id:
            logger.log(f"Skip {post.get('url')}: {post.get('error', 'no postId')}")
            continue
        if post_id in known_ids:
            continue
        known_ids.add(post_id)
        new_posts.append(post)

    OUTPUT_FILE.parent.mkdir(exist_ok=True)
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as file:
        json.dump(existing + new_posts, file, ensure_ascii=False, indent=2)

    logger.log(f'Got {len(posts)} item(s), {len(new_posts)} new post(s) added to {OUTPUT_FILE.name} '
               f'(total {len(existing) + len(new_posts)})')


if __name__ == '__main__':
    main()
