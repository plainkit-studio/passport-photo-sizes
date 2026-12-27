# Passport and visa photo sizes by country

This is a table of photo rules for 28 passports, visas and ID cards. It covers 22 countries and the Schengen visa.
Each row has a link to the official source and the date of the last check.

The sources were checked between 10 and 25 December 2026. The date of each row is in the column `checked_on`.
Rules can change after that date.

The issuing authority decides whether a photo is accepted. Read the official page before you print or upload a photo.

## Files

- `passport-photo-sizes.csv`: the table. 28 rows, 37 columns, one row per document.
- `DATA_DICTIONARY.md`: the meaning, unit and type of each column.
- `check_csv.py`: a small Python script that checks the table.
- `CHANGELOG.md`: what changed and when.
- `LICENSE`: the text of CC BY 4.0.

## What the table covers

- Size of the paper photo, and the head height and the eye line where the authority gives them.
- Pixels, file size, file format and DPI where the authority gives them.
- Background, in our short wording.
- Whether applicants can bring or upload their own photo, or need a photographer or a booth, where we have recorded it.

A number is in the table only if the official source states it, or if it is an official inch size converted to millimetres.
An empty cell means that we have not recorded an official value. It does not mean that anything is allowed.
Read the `notes` column together with the numbers. It says which application a number belongs to.

Countries: Australia, Austria, Belgium, Brazil, Canada, China, France, Germany, India, Indonesia, Italy, Japan, Mexico,
Netherlands, Poland, Portugal, South Korea, Spain, Turkey, Ukraine, United Kingdom, United States.

## What the table does not cover

- Other countries and other documents, for example driving licences and residence permits.
- Rules on glasses, head coverings, facial expression, paper and the age of the photo.
- Most special rules for babies and children.
- Differences between consulates. A consulate can ask for another size.

This table is not legal advice. We are not connected with any government agency.

## How to open the table

The file is UTF-8 without a byte order mark, comma separated, with a decimal point and one header row.

Excel: use Data > From Text/CSV, and choose the encoding 65001 (UTF-8) and the comma.
If you open the file with a double click, letters such as "ö" can look wrong, and in some regions all columns land in one.

Python:

```python
import csv

with open("passport-photo-sizes.csv", encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
```

R:

```r
sizes <- read.csv("passport-photo-sizes.csv", fileEncoding = "UTF-8", na.strings = "")
```

To check the table after a change, run `python3 check_csv.py`. The script needs Python 3.9 or newer and nothing else.

## How the numbers are checked

- The numbers are compared with the pages and documents of the authorities, not with other websites.
- AI tools compare the figures with the official sources. The publisher spot-checks the results and approves each release.
- For Indonesia the link goes to an archived copy of the official PDF.
- For the Schengen visa the source is the ICAO standard that the EU refers to.

## Where the table comes from

The table is made from the data of the page [Photo sizes by country](https://idsizer.com/passport-photo-sizes-by-country) on IDSizer.
IDSizer and this table are published by Plainkit Studio.
The page also shows our own working values, for example print layouts and suggested file sizes. They are not in this table.

## Corrections

If a number is wrong or out of date, open an issue or write to hello@plainkitstudio.com.
Please add a link to the official page.

## License

Copyright (c) 2026 Plainkit Studio. The files in this repository are available under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
You may copy, share and change them, also for commercial use, if you name the source, link to the license and say what you changed.

The license covers our work: the selection, the notes and the texts.
We claim no rights in the official numbers or in the official pages that the table links to.

Suggested credit:

> Plainkit Studio, "Passport and visa photo sizes by country", version 1.0.0,
> https://idsizer.com/passport-photo-sizes-by-country. License: CC BY 4.0, https://creativecommons.org/licenses/by/4.0/
