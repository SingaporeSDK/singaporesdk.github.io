# singaporesdk.github.io

- `index.html` (English) is the only page to edit by hand. `/es/`, `/ja/` and the other 17 language pages are generated.
- After any change to `index.html`: run `python3 _i18n/build.py`, then commit the generated pages too.
- New app card: also add a line `slug|tagline|description` to all 19 `_i18n/*.txt` files and its facts to `FACTS` in `_i18n/build.py`. The script says what is missing.
- English wording changed? Update the same line in all 19 files, then run `python3 _i18n/build.py --accept`.
- `python3 _i18n/build.py --check` must pass before opening a PR.
- Privacy policies stay in English.
