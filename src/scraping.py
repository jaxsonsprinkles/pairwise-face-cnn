# Scrape all followers and followers of followers of seed accounts
import instaloader
import os
from dotenv import load_dotenv
import json

# Make sure to load seed accounts and instagram data into a .env
load_dotenv()
seeds = os.getenv("SEED_ACCOUNTS").split(",")
profiles = {}
L = instaloader.Instaloader()

# Try to load existing session to avoid bot flags/rate limits
try:
    L.load_session_from_file()
except:
    L.login(os.getenv("INSTA_USERNAME"), os.getenv("INSTA_PASSWORD"))
    L.save_session_to_file()
# Go through all seed accounts and retrieve username and followers
for i, seed in enumerate(seeds):
    profile = instaloader.Profile.from_username(L.context, seed)
    profiles[profile.username] = {
        "username": profile.username,
        "followers": [f for f in profile.get_followers()]
    }

# Save to json
with open("instagram_data.json", "w") as f:
    json.dump(profiles, f, indent=4)

print("Dictionary successfully saved to data/instagram_data.json")
