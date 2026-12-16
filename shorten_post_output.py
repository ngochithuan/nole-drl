import json
from datetime import datetime, timedelta, timezone
from pathlib import Path

import logger

BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / 'data' / 'scraped_posts.json'
OUTPUT_FILE = BASE_DIR / 'data' / 'posts_short.json'

UTC7 = timezone(timedelta(hours=7))


def shorten(post):
    user = post.get('user') or {}
    return {
        'facebookUrl': post.get('facebookUrl'),
        'postId': post.get('postId'),
        'url': post.get('url'),
        'timestamp': datetime.fromtimestamp(post['timestamp'], UTC7).isoformat(),
        'user': {
            'id': user.get('id'),
            'name': user.get('name'),
            'profileUrl': user.get('profileUrl'),
        },
        'text': post.get('text', ''),
    }


def main():
    with open(INPUT_FILE, encoding='utf-8') as file:
        posts = json.load(file)

    # Bỏ qua mục lỗi và bài thiếu thời gian đăng
    short_posts = [shorten(p) for p in posts if 'error' not in p and p.get('timestamp') is not None]

    with open(OUTPUT_FILE, 'w', encoding='utf-8') as file:
        json.dump(short_posts, file, ensure_ascii=False, indent=2)

    logger.log(f'Shortened {len(short_posts)} post(s) and saved to {OUTPUT_FILE.name} '
               f'({len(posts) - len(short_posts)} skipped)')


if __name__ == '__main__':
    main()
