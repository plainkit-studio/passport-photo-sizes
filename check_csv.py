#!/usr/bin/env python3
"""Check passport-photo-sizes.csv: columns, types, ranges and source links.

Usage: python3 check_csv.py [file.csv]

Without an argument the script checks the file next to it. It uses only the standard
library and opens no web pages. Exit code 0: no problems. Exit code 1: problems, listed one per line.
"""
import csv
import datetime
import io
import re
import sys
from pathlib import Path

COLUMNS = [
    'country', 'country_code', 'document',
    'print_width_mm', 'print_height_mm', 'print_width_max_mm', 'print_height_max_mm',
    'print_width_in', 'print_height_in',
    'head_min_mm', 'head_max_mm', 'head_min_in', 'head_max_in', 'head_min_pct', 'head_max_pct',
    'eye_line_min_mm', 'eye_line_max_mm', 'eye_line_min_pct', 'eye_line_max_pct',
    'background',
    'digital_min_width_px', 'digital_min_height_px', 'digital_max_width_px', 'digital_max_height_px',
    'digital_recommended_width_px', 'digital_recommended_height_px',
    'file_min_kb', 'file_max_kb', 'file_formats', 'min_dpi',
    'own_photo_accepted', 'notes',
    'source_name', 'source_url', 'more_source_urls', 'checked_on', 'page_url',
]
NEVER_EMPTY = ['country', 'country_code', 'document', 'notes', 'source_name', 'source_url', 'checked_on', 'page_url']

# Limits that catch typing mistakes. They are not official rules.
RANGES = {'_mm': (10, 200), '_in': (0.5, 8), '_pct': (1, 100), '_px': (100, 10000), '_kb': (1, 51200), '_dpi': (72, 2400)}
WHOLE = ('_px', '_kb', '_dpi')

# The first value must not be larger than the second one.
ORDERED = [
    ('print_width_mm', 'print_width_max_mm'), ('print_height_mm', 'print_height_max_mm'),
    ('head_min_mm', 'head_max_mm'), ('head_min_in', 'head_max_in'), ('head_min_pct', 'head_max_pct'),
    ('head_max_mm', 'print_height_mm'), ('eye_line_max_mm', 'print_height_mm'),
    ('eye_line_min_mm', 'eye_line_max_mm'), ('eye_line_min_pct', 'eye_line_max_pct'),
    ('digital_min_width_px', 'digital_max_width_px'), ('digital_min_height_px', 'digital_max_height_px'),
    ('digital_min_width_px', 'digital_recommended_width_px'), ('digital_min_height_px', 'digital_recommended_height_px'),
    ('digital_recommended_width_px', 'digital_max_width_px'), ('digital_recommended_height_px', 'digital_max_height_px'),
    ('file_min_kb', 'file_max_kb'),
]
# Width and height are filled together or not at all.
PAIRS = [
    ('print_width_mm', 'print_height_mm'), ('print_width_max_mm', 'print_height_max_mm'), ('print_width_in', 'print_height_in'),
    ('digital_min_width_px', 'digital_min_height_px'), ('digital_max_width_px', 'digital_max_height_px'),
    ('digital_recommended_width_px', 'digital_recommended_height_px'),
]
# The same size in millimetres and inches. Authorities round, so 1 mm of difference is allowed.
SAME_SIZE = [('print_width_mm', 'print_width_in'), ('print_height_mm', 'print_height_in'),
             ('head_min_mm', 'head_min_in'), ('head_max_mm', 'head_max_in')]


def check_row(row):
    """Return the list of problems in one row."""
    problems = [f'{c} is empty' for c in NEVER_EMPTY if not row[c]]
    numbers = {}
    for column, value in row.items():
        if value != value.strip() or '\n' in value or '\r' in value:
            problems.append(f'{column}: extra space or line break')
        if value[:1] in ('=', '+', '-', '@'):
            problems.append(f'{column}: a spreadsheet can read this as a formula: {value[:30]!r}')
        unit = next((u for u in RANGES if column.endswith(u)), None)
        if unit is None or not value:
            continue
        if not re.fullmatch(r'\d+' if unit in WHOLE else r'\d+(\.\d+)?', value):
            problems.append(f'{column}: not a {"whole " if unit in WHOLE else ""}number: {value!r}')
            continue
        numbers[column] = float(value)
        low, high = RANGES[unit]
        if not low <= numbers[column] <= high:
            problems.append(f'{column}: {value} is outside {low} to {high}')
    for a, b in ORDERED:
        if a in numbers and b in numbers and numbers[a] > numbers[b]:
            problems.append(f'{a} ({row[a]}) is larger than {b} ({row[b]})')
    for a, b in PAIRS:
        if bool(row[a]) != bool(row[b]):
            problems.append(f'only one of {a} and {b} is filled')
    for mm, inches in SAME_SIZE:
        if mm in numbers and inches in numbers and abs(numbers[mm] - numbers[inches] * 25.4) > 1:
            problems.append(f'{mm} ({row[mm]}) and {inches} ({row[inches]}) are different sizes')

    if row['country_code'] and not re.fullmatch(r'[A-Z]{2}', row['country_code']):
        problems.append(f'country_code: {row["country_code"]!r} is not two capital letters')
    if row['own_photo_accepted'] not in ('', 'yes', 'no', 'partly'):
        problems.append(f'own_photo_accepted: unknown value {row["own_photo_accepted"]!r}')
    if row['file_formats'] and not re.fullmatch(r'[A-Z]+(; [A-Z]+)*', row['file_formats']):
        problems.append(f'file_formats: wrong form {row["file_formats"]!r}')
    urls = [('source_url', row['source_url']), ('page_url', row['page_url'])]
    urls += [('more_source_urls', u) for u in row['more_source_urls'].split()]
    for column, url in urls:
        if url and not re.fullmatch(r'https://[^\s/]+\.[^\s/]+/\S*', url):
            problems.append(f'{column}: not a full https address: {url!r}')
    if row['checked_on']:
        try:
            if datetime.datetime.strptime(row['checked_on'], '%Y-%m-%d').date() > datetime.date.today():
                problems.append(f'checked_on: {row["checked_on"]} is in the future')
        except ValueError:
            problems.append(f'checked_on: {row["checked_on"]!r} is not a date like 2026-12-31')
    return problems


def check_file(path):
    """Return (number of rows, list of problems)."""
    raw = path.read_bytes()
    problems = ['the file starts with a byte order mark'] if raw.startswith(b'\xef\xbb\xbf') else []
    try:
        table = list(csv.reader(io.StringIO(raw.decode('utf-8'), newline=''), strict=True))
    except UnicodeDecodeError as error:
        return 0, [f'the file is not UTF-8: {error}']
    except csv.Error as error:
        return 0, [f'the file is not a correct CSV: {error}']
    if not table or table[0] != COLUMNS:
        return max(len(table) - 1, 0), problems + ['the header row is not as in DATA_DICTIONARY.md']
    seen = {}
    for number, cells in enumerate(table[1:], start=2):
        if len(cells) != len(COLUMNS):
            problems.append(f'row {number}: {len(cells)} cells, expected {len(COLUMNS)}')
            continue
        row = dict(zip(COLUMNS, cells))
        problems += [f'row {number} ({row["document"]}): {p}' for p in check_row(row)]
        for column in ('document', 'page_url'):
            first = seen.setdefault((column, row[column]), number)
            if first != number:
                problems.append(f'row {number}: the same {column} as in row {first}')
    if len(table) == 1:
        problems.append('the table has no rows')
    return len(table) - 1, problems


def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('passport-photo-sizes.csv')
    rows, problems = check_file(path)
    for problem in problems:
        print(problem)
    print(f'{path.name}: {rows} rows, {len(problems)} problems')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
