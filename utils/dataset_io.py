"""Đọc file dataset.csv (định dạng tự gõ, không phải CSV chuẩn).

Cột `content` được bọc trong "..." nhưng dấu " bên trong không được escape,
xuống dòng là chữ "\\n". Vì vậy mỗi dòng được tách bằng regex neo vào 4 cột cuối.
"""
import re
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / 'data'
DATASET_FILE = DATA_DIR / 'dataset.csv'

COLUMNS = ['content', 'event_time', 'location', 'participant', 'output']

DT = r'(?:\d{1,2}:\d{2} )?\d{1,2}/\d{1,2}/\d{4}'
SPAN = rf'{DT}(?: *[-–] *{DT})?'               # mốc hoặc khoảng "bắt đầu - kết thúc"

ROW = re.compile(
    r'^(.*), *(?:[Tt]ừ +)?'                    # content (bỏ qua dấu cách / chữ "Từ" thừa trước event_time)
    rf'((?:{SPAN}(?: ?; ?{SPAN})*)?),'         # event_time: rỗng, hoặc một/nhiều SPAN cách nhau bởi ";"
    r'("(?:[^"]|"")*"|[^,"]*),'                # location
    r'("(?:[^"]|"")*"|[^,"]*),'                # participant
    r'([^,]*)$'                                # output
)


def unquote_content(content):
    if content.startswith('"') and content.endswith('"'):
        return content[1:-1]
    return content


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
        content, event_time, location, participant, output = m.groups()
        rows.append({
            'content': unquote_content(content),
            'event_time': event_time or None,
            'location': location.strip().strip('"').replace('""', '"'),
            'participant': participant.strip().strip('"').replace('""', '"'),
            'output': output.strip(),
        })
    return pd.DataFrame(rows, columns=COLUMNS)
