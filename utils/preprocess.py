import re
import unicodedata

try:
    from utils.dataset_io import DATA_DIR, iter_lines, unquote_content
except ImportError:  # chạy trực tiếp: python utils/preprocess.py
    from dataset_io import DATA_DIR, iter_lines, unquote_content

EMOJI = re.compile(
    '[\U0001F000-\U0001FAFF'    # emoji, biểu tượng
    '☀-➿'                     # ☀ ✨ ✅ ➖ ...
    '⬀-⯿'                      # ⬆ ⭐ ...
    '️‍]+'                        # ký tự nối / biến thể của emoji
)


def preprocess(text, remove_emoji=True):
    text = text.replace('\\n', '\n')              # "\n" dạng chữ -> xuống dòng thật
    text = unicodedata.normalize('NFKC', text)    # chuẩn hoá ký tự (vd. chữ in đậm 𝐅𝐁𝐀 -> FBA)
    if remove_emoji:
        text = EMOJI.sub(' ', text)
    text = re.sub(r'[ \t]+', ' ', text)
    text = '\n'.join(line.strip() for line in text.split('\n'))
    text = re.sub(r'\n{2,}', '\n', text)
    return text.lower().strip()                   # in thường


def preprocess_file(folder=DATA_DIR, input_name='dataset.csv', output_name='dataset_processed.csv'):
    input_path = folder / input_name
    with open(input_path, encoding='utf-8') as f:
        out = [f.readline().rstrip('\n')]  # giữ header

    for i, line, m in iter_lines(input_path):
        if not m:
            print(f'Dòng {i} sai định dạng, bỏ qua')
            continue
        content = preprocess(unquote_content(m.group(1))).replace('\n', '\\n')
        out.append(f'"{content}",{line[m.start(2):]}')

    with open(folder / output_name, 'w', encoding='utf-8') as f:
        f.write('\n'.join(out) + '\n')
    print(f'Processed {len(out) - 1} row(s) -> {folder / output_name}')


if __name__ == '__main__':
    preprocess_file()
