# Wesley Substack Scraper

Scrapes all 47 articles from [Jared Wesley's Decoding Politics Substack](https://drjaredwesley.substack.com) and saves them as `.txt` files.

## Setup (one time)

```bash
pip install requests beautifulsoup4
```

## Run

```bash
python scrape_wesley.py
```

Takes about 2 minutes. You'll see progress in the terminal:

```
[01/47] Fetching: Populism, Sovereignty, and Democracy in Alberta... OK (2341 words)
[02/47] Fetching: What Can We Do?... OK (1876 words)
...
[47/47] Fetching: Fair elections require more than counting votes... OK (1203 words)

==================================================
DONE: 47 succeeded, 0 failed
Articles saved to: /your/path/wesley_articles/

Next step: zip the 'wesley_articles' folder and upload it to Claude.
```

## Output

A `wesley_articles/` folder containing:
- One `.txt` file per article (named by slug)
- `index.txt` — master list of all articles
- `_results.json` — success/failure log

## After Running

Zip the `wesley_articles` folder and upload it to Claude to generate the 10,000-word essay.

**Mac/Linux:**
```bash
zip -r wesley_articles.zip wesley_articles/
```

**Windows:**
Right-click the `wesley_articles` folder → Send to → Compressed (zipped) folder
