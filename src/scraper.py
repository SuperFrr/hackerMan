import requests
from bs4 import BeautifulSoup

def scrape_hackernews():
    url = "https://news.ycombinator.com/"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("Failed to fetch data")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    titles = soup.find_all("span", class_="titleline")

    posts = []

    for t in titles:
        link = t.find("a")
        if link:
            post = {
                "title": link.text,
                "link": link["href"]
            }
            posts.append(post)

    return posts