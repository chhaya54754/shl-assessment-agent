import requests
from bs4 import BeautifulSoup
import json

url = "https://www.shl.com/solutions/products/product-catalog/"

headers = {
    "User-Agent": "Mozilla/5.0"
}

response = requests.get(url, headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

cards = soup.find_all("article")

assessments = []

for card in cards:
    try:
        title_tag = card.find(["h2", "h3"])

        if not title_tag:
            continue

        name = title_tag.text.strip()

        p_tag = card.find("p")
        description = p_tag.text.strip() if p_tag else "No description"

        a_tag = card.find("a", href=True)

        if not a_tag:
            continue

        link = a_tag["href"]

        if not link.startswith("http"):
            link = "https://www.shl.com" + link

        assessment = {
            "name": name,
            "description": description,
            "url": link,
            "test_type": "Unknown"
        }

        assessments.append(assessment)

    except Exception as e:
        print("Error:", e)

with open("catalog.json", "w", encoding="utf-8") as f:
    json.dump(assessments, f, indent=4, ensure_ascii=False)

print(f"Saved {len(assessments)} assessments")
