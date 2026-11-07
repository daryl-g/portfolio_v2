# Fetch the last 5 posts from my Substack blog and update the JSON file if needed

# Imports
import os
import json
import requests

from loguru import logger
from datetime import datetime
from dotenv import load_dotenv
from requests.models import Response
from requests.exceptions import HTTPError

# Load environment variables
_ = load_dotenv()

# 1. Check existing JSON file
file_path: str = "src/lib/data/articles_list.json"
current_posts: list[dict[str, str]] = []

if os.path.isfile(path=file_path):
    logger.success("Blog articles list exists!")
    
    with open(file=file_path, encoding="utf-8") as f:
        current_posts = json.load(fp=f)
        f.close()
else:
    logger.error("Blog articles list not found.")

# 2. Fetch latest articles from Substack API
headers: dict[str, str] = {
    "connect.sid": os.environ["SUBSTACK_CONNECT_SID"],
    "Referer": "https://www.talking-tactics.com/archive",
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/155.0.0.0 Safari/537.36"
}
res: Response = requests.get(
    url="https://www.talking-tactics.com/api/v1/archive?sort=new&search=&limit=5",
    headers=headers
)

try:
    res.raise_for_status()

    if res.status_code == 200:
        logger.success("Successfully fetched latest articles from the blog.")
        latest_posts = res.json()

        ## Map the API data with the existing data
        formatted_list: list[dict[str, str]] = []

        for post in latest_posts["posts"]:
            # Sanity check
            logger.info(f"Article title: {post["title"]}")

            # Expected data
            info: dict[str, str] = {
                "title_img": "",
                "alt_img": "",
                "title": "",
                "desc": "",
                "date": "",
                "link": ""
            }

            post_date: datetime = datetime.fromisoformat(post["post_date"].replace("Z", "+00:00"))

            info["title_img"] = post["cover_image"]
            info["title"] = post["title"]
            info["desc"] = post["subtitle"]
            info["date"] = f"{post_date:%b} {post_date.day}"
            info["link"] = post["canonical_url"]

            formatted_list.append(info)

        # 3. Compare the two articles list
        if current_posts != formatted_list:
            logger.info("New article(s) found, updating articles list...")

            with open(file=file_path, mode="w", encoding="utf-8") as f:
                json.dump(obj=formatted_list, fp=f, ensure_ascii=False, indent=4)
        else:
            logger.warning("No new article found, not updating articles list.")

except HTTPError as error:
    logger.error(f"Unable to fetch latest articles from the blog. Request status code: {res.status_code}")