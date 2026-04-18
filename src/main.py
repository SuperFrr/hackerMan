import json
import os
from scraper import scrape_hackernews
from analyzer import analyze_post

def main():
    # Step 1: Scrape data
    posts = scrape_hackernews()

    # Step 2: Analyze posts
    for post in posts:
        post["threat_score"] = analyze_post(post["title"])

    # Step 3: Find high-risk posts
    high_risk_posts = [p for p in posts if p["threat_score"] >= 4]

    print("\n=== HIGH RISK POSTS ===")
    for p in high_risk_posts:
        print(f"[Score: {p['threat_score']}] {p['title']}")

    # Step 4: Save data
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(BASE_DIR, "data", "raw", "posts.json")

    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w") as f:
        json.dump(posts, f, indent=4)

    print("\nSaved", len(posts), "posts")

if __name__ == "__main__":
    main()