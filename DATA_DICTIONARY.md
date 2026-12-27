# Data dictionary

One row is one document. An empty cell means that we have not recorded an official value.

Types: "text" is any text, "number" is a whole or decimal number with a decimal point, "integer" is a whole number,
"date" is YYYY-MM-DD.

| Column | Type, unit | Meaning |
| --- | --- | --- |
| `country` | text | Country name in English. The Schengen visa has "Schengen Area (EU)". |
| `country_code` | text | Two-letter country code (ISO 3166-1). The Schengen visa has `EU`, which is not a country. |
| `document` | text | Document that the photo is for. Some names also have the local name in brackets. |
| `print_width_mm` | number, mm | Width of the paper photo. |
| `print_height_mm` | number, mm | Height of the paper photo. For the Italian ID card it is the minimum. |
| `print_width_max_mm` | number, mm | Largest width. Filled only if the main source gives a range. `print_width_mm` is then the smallest width. |
| `print_height_max_mm` | number, mm | Largest height. Filled only if the main source gives a range. `print_height_mm` is then the smallest height. |
| `print_width_in` | number, inches | Width in inches. Filled for four rows where the authority writes inches: US passport, US visa, Canada and Indian visa. |
| `print_height_in` | number, inches | Height in inches, for the same rows. |
| `head_min_mm` | number, mm | Smallest height of the head on the paper photo, from the chin to the top of the head. |
| `head_max_mm` | number, mm | Largest height of the head on the paper photo. |
| `head_min_in` | number, inches | `head_min_mm` in inches, where the authority writes inches. |
| `head_max_in` | number, inches | `head_max_mm` in inches, where the authority writes inches. |
| `head_min_pct` | number, % | Smallest height of the head as a percentage of the photo height. |
| `head_max_pct` | number, % | Largest height of the head as a percentage of the photo height. |
| `eye_line_min_mm` | number, mm | Smallest distance from the bottom edge of the paper photo to the eyes. |
| `eye_line_max_mm` | number, mm | Largest distance from the bottom edge of the paper photo to the eyes. |
| `eye_line_min_pct` | number, % | Smallest distance from the bottom edge to the eyes as a percentage of the photo height. |
| `eye_line_max_pct` | number, % | Largest distance from the bottom edge to the eyes as a percentage of the photo height. |
| `background` | text | Background, in our short wording. |
| `digital_min_width_px` | integer, pixels | Smallest width of the digital photo. |
| `digital_min_height_px` | integer, pixels | Smallest height of the digital photo. |
| `digital_max_width_px` | integer, pixels | Largest width of the digital photo. |
| `digital_max_height_px` | integer, pixels | Largest height of the digital photo. |
| `digital_recommended_width_px` | integer, pixels | Width that the authority recommends but does not require. |
| `digital_recommended_height_px` | integer, pixels | Height that the authority recommends but does not require. |
| `file_min_kb` | integer, KB | Smallest file size. |
| `file_max_kb` | integer, KB | Largest file size. 1 MB is written as 1024 KB. |
| `file_formats` | text | File formats that the authority names, separated by a semicolon and a space. JPEG and JPG are both written as `JPG`. |
| `min_dpi` | integer, dots per inch | Lowest resolution that the authority requires, for a print, a scan or a file. |
| `own_photo_accepted` | `yes`, `no`, `partly` | Whether applicants can bring or upload their own photo. `yes`: the rules that we read do not ask for a photographer or a booth. `no`: the authority takes the photo, or asks for a photographer or a booth. `partly`: only in some cases, see `notes`. Empty: not recorded. |
| `notes` | text | Exceptions, and the application that the numbers belong to. |
| `source_name` | text | Name of the main official source. |
| `source_url` | URL | Address of the main official source. Never empty. |
| `more_source_urls` | URLs | Other official pages and documents that we used, separated by a space. |
| `checked_on` | date | Date of the last check of the row. |
| `page_url` | URL | IDSizer page with a longer description of the document. |

## Notes on the numbers

- **Inches.** The US rows and the Indian visa row are defined in inches. We convert them and round to 0.1 mm:
  2 in is 50.8 mm, 1 3/8 in is 34.9 mm. The authorities round to whole millimetres, for example 51 mm and 35 mm.
  For Canada the authority gives millimetres and rounded inches, so the two do not match exactly.
- **Head height.** Authorities do not all measure in the same way. South Korea and France, for example, leave out the hair.
  For the Italian passport the percentage is the face from the chin to the forehead.
- **Paper and digital.** Millimetres and inches are for paper photos. Pixels, KB and file formats are for digital photos.
  A percentage can be for either of them, see `notes`.
- **More than one limit.** If an authority has several limits, for example for two websites, the table has one of them and `notes` has the other.
