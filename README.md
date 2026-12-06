# Christmas in Portugal: the book

A page-turning coffee-table book for Liana and Shelly's trip, 14 to 22 December 2026. One chapter per stop, with the history, a timeline, facts, a quote, maps and diagrams, and photos from Wikimedia Commons. Built 6 Dec 2026.

- `content.py`: every word in the book, and which picture goes where (by key).
- `build_book.py`: builds `index.html` from `content.py`, `viewer.html` and `img/`.
- `viewer.html`: the page-turning viewer (arrows, swipe, contents, full screen, print).
- `img/<key>.jpg` and `credits.json`: the pictures and their author and license.
- `tools/commons.py`: fetches a Commons picture with its credit: `python3 tools/commons.py search "Óbidos castle"`, then `python3 tools/commons.py get <key> "File:Title.jpg"`.
- `memories/<chapter id>/`: photos from the trip, one folder per chapter.

## Rebuild

    cd ~/Active/"Liana and Shelly Christmas Visit/book"
    python3 build_book.py --check

`--check` also runs the humanizer scan on all the copy. To look at every page laid out flat, open `index.html?grid` through a local server (`python3 -m http.server`); overflowing pages show a red outline.

## After the trip: adding memories

Drop photos (jpg, png or heic) into `memories/<chapter id>/`, for example `memories/04-sintra/`. They fill the memory pages three at a time, in file-name order, so name them `01.jpg`, `02.jpg` and so on. A `caption.txt` in the folder prints under the first page of that chapter. Rebuild, then commit and push.

## Printing

The Print button (or `index.html?print`) lays out every page at 6.25 x 8.33 inches, one per sheet, with backgrounds on. For the printed gift, export to PDF from Chrome with "Background graphics" ticked and send that to a photo-book printer.

## Review copy

GitHub Pages: https://luisfilipemedeiros1.github.io/portugal-christmas-book-2026/ (repo luisfilipemedeiros1/portugal-christmas-book-2026). Edit, rebuild, commit and push. Not indexed (robots.txt and a noindex tag).

Keep out of the book: anything private about the trip's plans or the people on it, booking or phone numbers, and street addresses.
