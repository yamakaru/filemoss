# FileMoss

Free, private office tools: PDF, image and spreadsheet converters plus everyday calculators. Every tool runs 100% in the browser, so files never leave the user's device.

Live: https://filemoss.pages.dev

- `python3 build.py`: generates the static site into `dist/`
- `./test_all.sh`: builds the site, then runs unit tests (`tests/test_core.js`) and real-Chrome end-to-end tests (`tests/test_browser.js`) against the sample files in `tests/samples/`
- Set `BASE=https://filemoss.pages.dev node tests/test_browser.js` to test the live site.

## Rotating the IndexNow key (only when a deploy is approved)

A new key may already be waiting locally in `.indexnow_key.next` (gitignored, mode 600). Leave `.indexnow_key` and the current `dist/` on the live key until deploy is approved.

When ready to rotate:

1. `mv .indexnow_key.next .indexnow_key`
2. Rebuild the site (`python3 build.py`) so `dist/` gets the new key file and `_worker.js` is updated
3. Deploy `dist/` with the usual Direct Upload (`wrangler pages deploy`)
4. Ping IndexNow with the new key so search engines pick up the change

Do not commit `.indexnow_key`, `.indexnow_key.next`, or `dist/`.

## C4 English rewrite and `legacy_en/` (pre-translation)

- `content/c4_en/<slug>.json` holds the rewritten English guide and FAQ for 14 tool pages (PorchMath 8, FileMoss 6). `build.py` loads them over the tool definitions.
- Only the English page uses the new text. Every other language keeps its previous body: `i18n.py` localizes those pages from `legacy_en/<slug>.html` (a snapshot of the pre-C4 English page) so cached translations are still used and nothing needs `--translate`.
- When the new text has been translated, delete the matching `legacy_en/<slug>.html`. Run `python3 i18n.py ... --estimate` first and get approval for credits.
- The rewritten `d` (meta description) of image-resizer is stored as `d_page`: it only changes that page's own meta description, subtitle and JSON-LD. The card text on other pages still uses the old `d` because the new sentence has no cached translation.
