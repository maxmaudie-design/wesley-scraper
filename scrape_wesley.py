"""
Jared Wesley Substack Scraper
Fetches all 47 articles from drjaredwesley.substack.com and saves as .txt files.

Usage:
    pip install requests beautifulsoup4
    python scrape_wesley.py

Output: ./wesley_articles/ folder with one .txt file per article + index.txt
When done, zip the folder and upload it to Claude.
"""

import requests
from bs4 import BeautifulSoup
import time
import os
import json

OUTPUT_DIR = "wesley_articles"
os.makedirs(OUTPUT_DIR, exist_ok=True)

ARTICLES = [
    ("populism-sovereignty-and-democracy", "JAN 19, 2026", "Populism, Sovereignty, and Democracy in Alberta"),
    ("what-can-we-do", "DEC 12, 2025", "What Can We Do?"),
    ("real-conservatives-respect-and-defend", "DEC 7, 2025", "Real conservatives respect and defend courts"),
    ("theres-no-i-in-team", "NOV 18, 2025", "There's No I in Team"),
    ("what-happens-when-you-call-your-mla", "NOV 16, 2025", "What happens when you call your MLA?"),
    ("why-use-the-notwithstanding-clause", "NOV 15, 2025", "Why use the notwithstanding clause?"),
    ("defying-the-lougheed-doctrine", "NOV 9, 2025", "Defying the Lougheed Doctrine"),
    ("can-they-must-they-should-they", "OCT 31, 2025", "Can they? Must they? Should they?"),
    ("alberta-strong-and-free-notwithstanding", "OCT 27, 2025", "Alberta Strong and Free, Notwithstanding"),
    ("pluralism-populism-and-the-university", "OCT 16, 2025", "Pluralism, Populism and the University"),
    ("taco-meet-daco", "SEP 20, 2025", "TACO, meet DACO"),
    ("albertas-citizenship-marker-plan", "SEP 15, 2025", "Alberta's Citizenship Marker Plan"),
    ("a-new-way-to-relate", "SEP 12, 2025", "A New Way to Relate"),
    ("hows-alberta-doing-really", "JUN 26, 2025", "How's Alberta doing, really?"),
    ("what-not-to-do", "JUN 12, 2025", "What not to do"),
    ("5-lessons-from-1995", "JUN 5, 2025", "5 Lessons from 1995"),
    ("charting-albertas-future", "MAY 5, 2025", "Charting Alberta's Future"),
    ("carneys-federalism-dilemma", "MAY 2, 2025", "Carney's Federalism Dilemma"),
    ("danielle-smiths-electoral-reforms", "APR 29, 2025", "Danielle Smith's Electoral Reforms Are Straight from the Trump Playbook"),
    ("stuck-at-the-crossroads", "APR 29, 2025", "Stuck at the Crossroads"),
    ("losing-matters", "APR 27, 2025", "Losing Matters"),
    ("whats-woke", "APR 24, 2025", "What's woke?"),
    ("poilievre-and-the-notwithstanding", "APR 15, 2025", "Poilievre and the Notwithstanding Clause"),
    ("western-defeatism", "APR 3, 2025", "Western Defeatism"),
    ("western-alienation-20", "MAR 15, 2025", "Western Alienation 2.0"),
    ("ucpaytoplay-scandal-deserves-a-public", "MAR 6, 2025", "UCPayToPlay Scandal Deserves a Public Inquiry"),
    ("from-i-to-we-the-evolution-of-canadian", "MAR 6, 2025", "From I to We: The Evolution of Canadian Nationalism"),
    ("reading-the-moment", "MAR 3, 2025", "Reading the Moment"),
    ("the-anatomy-of-a-political-scandal", "FEB 7, 2025", "The Anatomy of a Political Scandal"),
    ("beyond-trudeau-the-ucps-next-political", "JAN 30, 2025", "Beyond Trudeau: The UCP's Next Political Adversaries"),
    ("adieu-team-canada", "DEC 11, 2024", "Adieu, Team Canada?"),
    ("populism-freedom-and-democracy-in", "NOV 24, 2024", "Populism, freedom, and democracy in Alberta (and beyond)"),
    ("how-did-we-lose-common-ground", "OCT 15, 2024", "How did we lose common ground?"),
    ("whats-the-big-deal-with-voter-id", "MAY 7, 2024", "What's the big deal with voter ID?"),
    ("aint-no-party-like-a-local-party", "MAY 5, 2024", "To party or not?"),
    ("when-politicians-pick-their-voters", "MAY 3, 2024", "When politicians pick their voters"),
    ("the-ucp-is-a-threat-to-democracy", "APR 30, 2024", "The UCP is a threat to democracy"),
    ("alberta-needs-a-few-good-tories", "APR 28, 2024", "Alberta needs a few good tories"),
    ("theyve-jumped-the-shark", "APR 25, 2024", "They've jumped the shark"),
    ("poilievres-wildrose-thorn", "APR 11, 2024", "Poilievre's Wildrose Thorn"),
    ("more-resources-and-red-tape", "APR 10, 2024", "More Resources and Red Tape"),
    ("a-pensioners-guide-to-surviving-thanksgiving", "OCT 4, 2023", "A Pensioner's Guide to Surviving Thanksgiving Dinner"),
    ("no-kidding", "SEP 30, 2023", "No kidding"),
    ("the-politics-of-pensions", "SEP 22, 2023", "The Politics of Pensions"),
    ("someone-has-to-lose", "MAY 29, 2023", "Someone has to lose"),
    ("this-is-not-a-prediction", "APR 28, 2023", "This is not a prediction"),
    ("fair-elections-require-more-than", "APR 14, 2023", "Fair elections require more than counting votes"),
]

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Accept-Language": "en-US,en;q=0.5",
}

def fetch_article(slug, max_retries=3):
    url = f"https://drjaredwesley.substack.com/p/{slug}"
    for attempt in range(max_retries):
        try:
            resp = requests.get(url, headers=HEADERS, timeout=20)
            if resp.status_code == 200:
                soup = BeautifulSoup(resp.text, "html.parser")
                content = None
                for selector in [
                    "div.available-content",
                    "div.post-content",
                    "article",
                    "div[class*='body']",
                ]:
                    content = soup.select_one(selector)
                    if content and len(content.get_text(strip=True)) > 200:
                        break
                if not content:
                    paragraphs = soup.find_all("p")
                    text = "\n\n".join(p.get_text(strip=True) for p in paragraphs if len(p.get_text(strip=True)) > 30)
                else:
                    for tag in content.find_all(["script", "style", "button", "nav"]):
                        tag.decompose()
                    text = content.get_text(separator="\n\n", strip=True)
                if len(text) > 300:
                    return text, resp.status_code, None
                else:
                    return None, resp.status_code, "Content too short (possibly paywalled)"
            elif resp.status_code == 429:
                wait = 10 * (attempt + 1)
                print(f"  Rate limited. Waiting {wait}s...")
                time.sleep(wait)
            else:
                return None, resp.status_code, f"HTTP {resp.status_code}"
        except Exception as e:
            if attempt < max_retries - 1:
                time.sleep(3)
            else:
                return None, 0, str(e)
    return None, 0, "Max retries exceeded"


results = {"success": [], "failed": []}
index_lines = ["# Jared Wesley - Decoding Politics: Article Index\n"]

print(f"Starting scrape of {len(ARTICLES)} articles...")
print(f"Saving to: {os.path.abspath(OUTPUT_DIR)}\n")

for i, (slug, date, title) in enumerate(ARTICLES, 1):
    out_path = os.path.join(OUTPUT_DIR, f"{slug}.txt")
    if os.path.exists(out_path) and os.path.getsize(out_path) > 500:
        print(f"[{i:02d}/{len(ARTICLES)}] SKIP (exists): {title}")
        results["success"].append(slug)
        index_lines.append(f"- [{date}] {title} -> {slug}.txt")
        continue
    print(f"[{i:02d}/{len(ARTICLES)}] Fetching: {title}...", end=" ", flush=True)
    text, status, error = fetch_article(slug)
    if text:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(f"# {title}\n## {date}\n## URL: https://drjaredwesley.substack.com/p/{slug}\n\n")
            f.write(text)
        word_count = len(text.split())
        print(f"OK ({word_count} words)")
        results["success"].append(slug)
        index_lines.append(f"- [{date}] {title} -> {slug}.txt")
    else:
        print(f"FAILED ({error})")
        results["failed"].append({"slug": slug, "title": title, "error": error, "status": status})
        index_lines.append(f"- [{date}] FAILED: {title} -- {error}")
    time.sleep(1.5)

with open(os.path.join(OUTPUT_DIR, "index.txt"), "w") as f:
    f.write("\n".join(index_lines))
with open(os.path.join(OUTPUT_DIR, "_results.json"), "w") as f:
    json.dump(results, f, indent=2)

print(f"\n{'='*50}")
print(f"DONE: {len(results['success'])} succeeded, {len(results['failed'])} failed")
print(f"Articles saved to: {os.path.abspath(OUTPUT_DIR)}/")
print("\nNext step: zip the 'wesley_articles' folder and upload it to Claude.")
if results["failed"]:
    print("\nFailed articles:")
    for item in results["failed"]:
        print(f"  - {item['title']}: {item['error']}")
