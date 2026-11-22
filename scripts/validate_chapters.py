from pathlib import Path
import re
root=Path(__file__).resolve().parents[1]
files=sorted((root/'chapters').glob('*.md'))
assert len(files)==12, f'Expected 12 chapter files; found {len(files)}'
for number, file in enumerate(files,1):
    text=file.read_text(encoding='utf-8')
    assert re.search(rf'^# Chapter {number}: ',text,re.M), f'Invalid chapter title: {file}'
    assert re.search(rf'^## {number}\.\d+\b',text,re.M), f'Missing numbered sections: {file}'
print('Validated 12 numbered chapter files and section headings')
