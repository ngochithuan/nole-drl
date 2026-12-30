"""Đọc file dataset.csv (định dạng tự gõ, không phải CSV chuẩn).

Cột `text` được bọc trong "..." nhưng dấu " bên trong không được escape,
xuống dòng là chữ "\\n". Vì vậy mỗi dòng được tách ở hai dấu phẩy cuối cùng (page và label không chứa dấu phẩy).
`page` là slug trang Facebook (vd. it.tdtu.edu.vn), hoặc "unknown" nếu chưa rõ. Không dùng làm feature.
"""
import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / 'data'
DATASET_FILE = DATA_DIR / 'dataset.csv'

COLUMNS = ['text', 'page', 'label']

# Mốc / khoảng thời gian dạng "[HH:MM ]DD/MM/YYYY[ - ...]", giữ lại để trích thời gian sự kiện sau này
DT = r'(?:\d{1,2}:\d{2} )?\d{1,2}/\d{1,2}/\d{4}'
SPAN = rf'{DT}(?: *[-–] *{DT})?'

ROW = re.compile(r'^(.*),([\w.-]+),([^,]*)$')  # text, page, label


def unquote_text(text):
    if text.startswith('"') and text.endswith('"'):
        return text[1:-1]
    return text


def iter_lines(path):
    """Trả về (số dòng, dòng, match) cho mọi dòng dữ liệu không rỗng; match = None nếu sai định dạng."""
    with open(path, encoding='utf-8') as f:
        next(f)  # bỏ header
        for i, line in enumerate(f, start=2):
            line = line.rstrip('\n')
            if line:
                yield i, line, ROW.match(line)


def load_dataset(path=DATASET_FILE):
    import pandas as pd

    rows = []
    for i, _, m in iter_lines(path):
        if not m:
            print(f'Dòng {i} sai định dạng')
            continue
        text, page, label = m.groups()
        rows.append({'text': unquote_text(text), 'page': page, 'label': label.strip()})
    return pd.DataFrame(rows, columns=COLUMNS)
