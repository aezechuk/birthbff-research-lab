import requests
import pandas as pd
from bs4 import BeautifulSoup

url = "https://womendeservebetter.com/what-to-expect-during-labor-a-birth-doula-explains"

headers = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/122.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

response = requests.get(url, headers=headers, timeout=10)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

page_title = soup.title.get_text(strip=True) if soup.title else ""

rows = []
current_heading = ""

for element in soup.find_all(["h1", "h2", "h3", "p"]):
    text = element.get_text(strip=True)

    if not text:
        continue

    if element.name in ["h1", "h2", "h3"]:
        current_heading = text
        rows.append({
            "source_url": url,
            "page_title": page_title,
            "element_type": element.name,
            "section_heading": current_heading,
            "content_text": ""
        })

    elif element.name == "p":
        rows.append({
            "source_url": url,
            "page_title": page_title,
            "element_type": "p",
            "section_heading": current_heading,
            "content_text": text
        })

print("Status code:", response.status_code)
print("Page title:", page_title)
print("Rows collected:", len(rows))

df = pd.DataFrame(rows)
df.to_csv("cbe_page_extract_structured.csv", index=False)

print(f"Saved {len(df)} rows to cbe_page_extract_structured.csv")