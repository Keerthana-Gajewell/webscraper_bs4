from bs4 import BeautifulSoup

def parse_quotes_from_page(html):
    soup = BeautifulSoup(html, "html.parser")
    quotes = []
    for q in soup.select("div.quote"):
        text_tag = q.select_one("span.text")
        author_tag = q.select_one("small.author")
        tags = [t.get_text(strip=True) for t in q.select("div.tags a.tag")]
        if text_tag and author_tag:
            quotes.append({
                "quote": text_tag.get_text(strip=True),
                "author": author_tag.get_text(strip=True),
                "tags": tags
            })
    return quotes
