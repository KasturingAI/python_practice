import json
from pathlib import Path


def read_from_file():
    read_file = Path('inventory.json')
    content = read_file.read_text('utf-8')
    file_content = json.loads(content)
    for key in file_content:
        print(key)


read_from_file()