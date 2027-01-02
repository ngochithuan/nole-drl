# soda-tdtu

Accuracy: 

0.8983050847457628
0.8840579710144928  FEEE
0.9078947368421053  FSS
0.83
0.8901098901098901  khudtdt (now)
0.8888888888888888  hoa.XHNV.TDTU
0.8834951456310680  laodongvacongdoan
0.9082568807339450  K.MTBHLD
0.8918918918918919  MTCN (too few post, consider remove from page list)
0.8632478632478633  qtkd.tdt
0.8559322033898306  finance.tdtu.edu.vn (thuần share, vote ban)
                    ttk.tdtu (thuần share, ban)
0.8709677419354839  khoaduoctdtu
0.8692307692307693  tdtu.tmot
0.8865248226950354  pcthssv.tdtu
0.8590604026845637  it.tdtu
0.8709677419354839
0.8742138364779874  doanhoitcnh.tdt.edu.vn (khong lay post)
0.874251497005988   fbaconnections
0.872093023255814   KhoaToanThongKeTDTU

## Stack
ReactJS, Python

Deploy:

  UI: Cloudflare Pages

  BE:

  Scraper: GitHub Actions

  DB + Backend: Supabase

## Note
true:  10 3
maybe:  8 4
false: 15 15

## Todo

Core
- [x] Dataset (true/false/maybe)
- [x] Classifier
- [ ] Log after GetPost
- [ ] GetPost from last time
- [ ] "Maybe" post catagory

# Addition
- [ ] Bookmark
- [ ] Mark as done
- [ ] Report

- [ ] Feedback page
- [ ] Discord server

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

change to: get all new posts since last time get posts (to reduce miss or delay posts when page post more than I scarp)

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
