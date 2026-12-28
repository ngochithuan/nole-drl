# soda-tdtu

Current accuracy: 0.8983050847457628

## Stack
ReactJS, Python

Deploy:

  UI: Cloudflare Pages

  BE:

  Scraper: GitHub Actions

  DB + Backend: Supabase

## Note
true:  10 posts

maybe:  8

false: 15

## Setup
```bash
python -m venv venv && source venv/bin/activate
pip install -r requirements.txt
# .env: API_TOKEN=<Apify token>
# private/pages.txt: mỗi dòng một URL trang Facebook
```

## Run
```bash
python get_posts.py              # scrape -> data/scraped_posts.json (bỏ qua bài trùng postId)
python shorten_post_output.py    # -> data/posts_short.json
python utils/preprocess.py       # data/dataset.csv -> data/dataset_processed.csv
python dataset_test.py           # xem dataset dạng DataFrame
cd website && npm start          # copy data/posts_short.json -> public/available_posts.json
```

## scrape
18:00 - 2post/page (at first)

-> log each time scrape
[18:00:00 - dd:mm:YYYY] - get x post(s)

## log_extractor (TODO - chưa làm)
from main log file
extract logs by page -> main purpose is changing the number of post to suitable for each page's posting frequency

## Get new post
If already have post (same postId) -> skip, not add into data
(`data/scraped_posts.json` is merged, not overwritten)

## Shorten post output json file
```json
{
    "facebookUrl": Page's url,
    "postId": Post id,
    "url": Post url,
    "timestamp": convert unix epoch time into local time (UTC+7)
    "user": {
      "id": Page's id,
      "name": Page's name,
      "profileUrl": Page's url,
    },
    "text": Page's post content,
},
```
