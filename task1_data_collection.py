import requests
import json
import datetime
import os
import time

'''
As of my obesravations 
if category is Other getting 284 storys
if category is Techonology geting 152 storys
if category is worldnews getting 13 storys
if category is sports geting 13 storys
if category is science getting 7 storys
if category is entertainment getting 31
284+152+13+13+7+31 = 500 

after runing below code as per rquirement 83 storys saved in .json file 

'''

# Configurations
TOP_STORIES_URL = 'https://hacker-news.firebaseio.com/v0/topstories.json'
HEADERS = {"User-Agent": "TrendPulse/1.0"}

category = {
    'technology': 'AI, software, tech, code, computer, data, cloud, API, GPU, LLM',
    'worldnews': 'war, government, country, president, election, climate, attack, global',
    'sports': 'NFL, NBA, FIFA, sport, game, team, player, league, championship',
    'science': 'research, study, space, physics, biology, discovery, NASA, genome',
    'entertainment': 'movie, film, music, Netflix, game, book, show, award, streaming',
}

# 

date_str = datetime.datetime.now().strftime("%Y%m%d")
os.makedirs("data", exist_ok=True)
file_path = f"data/trends_{date_str}.json"

# Fetch story IDs

def fetch_story_ids():
    try:
        response = requests.get(TOP_STORIES_URL, headers=HEADERS)
        return response.json()
    except Exception as ex:
        print("Failed to fetch story IDs:", ex)
        return []

# Extract category

def extract_category(title):
    if not title:
        return 'Other'

    title = title.lower()

    for cat, keywords in category.items():
        for key in keywords.split(','):
            if key.strip().lower() in title:
                return cat

    return 'Other'


# Fetch single story

def fetch_story(story_id):
    try:
        url = f'https://hacker-news.firebaseio.com/v0/item/{story_id}.json'
        response = requests.get(url, headers=HEADERS)
        data = response.json()

        if not data:
            return None

        title = data.get('title')
        cat = extract_category(title)

        return {
            "post_id": data.get('id'),
            "title": title,
            "category": cat,
            "score": data.get('score'),
            "num_comments": data.get('descendants'),
            "author": data.get('by'),
            "collected_at": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

    except Exception as ex:
        print(f"Failed to fetch story {story_id}:", ex)
        return None


# Main logic

story_ids = fetch_story_ids()

stories_by_category = {cat: [] for cat in category}
stories_data = []

for story_id in story_ids:  

    story = fetch_story(story_id)

    if not story:
        continue

    cat = story['category']

    if cat in stories_by_category and len(stories_by_category[cat]) < 25:
        stories_by_category[cat].append(story)

    if all(len(stories_by_category[c]) >= 25 for c in category):
        break

# Combine + apply sleep per category

for cat in category:
    stories_data.extend(stories_by_category[cat])
    time.sleep(2)   

# Save to file

with open(file_path, 'w') as f:
    json.dump(stories_data, f, indent=4)

print(f"Collected {len(stories_data)} stories. Saved to {file_path}")
        
