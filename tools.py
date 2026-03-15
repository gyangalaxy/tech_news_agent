import requests
from langchain.tools import tool

HN_BASE = "https://hacker-news.firebaseio.com/v0"

@tool
def get_top_stories(limit: int = 10):
    """Fetch top HackerNews stories"""

    ids = requests.get(f"{HN_BASE}/topstories.json").json()

    stories = []

    for i in ids[:limit]:
        item = requests.get(f"{HN_BASE}/item/{i}.json").json()

        stories.append({
            "title": item.get("title"),
            "url": item.get("url"),
            "score": item.get("score"),
            "author": item.get("by"),
            "comments": item.get("descendants", 0),
        })

    return stories


@tool
def get_story_comments(story_id: int):
    """Fetch comments of a HackerNews story"""

    story = requests.get(
        f"{HN_BASE}/item/{story_id}.json"
    ).json()

    comment_ids = story.get("kids", [])[:10]

    comments = []

    for cid in comment_ids:
        c = requests.get(f"{HN_BASE}/item/{cid}.json").json()

        if c and "text" in c:
            comments.append(c["text"])

    return comments