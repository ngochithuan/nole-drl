import logging
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent / 'log.txt'

_logger = logging.getLogger('soda')
if not _logger.handlers:
    _logger.setLevel(logging.INFO)
    _file = logging.FileHandler(LOG_FILE, encoding='utf-8')
    _file.setFormatter(logging.Formatter('%(asctime)s | %(message)s', '%Y-%m-%d %H:%M:%S'))
    _logger.addHandler(_file)
    _logger.addHandler(logging.StreamHandler())  # in ra console luôn


def log(msg: str):
    """Ghi vào log.txt (định dạng 'YYYY-mm-dd HH:MM:SS | msg') và in ra console."""
    _logger.info(msg)
