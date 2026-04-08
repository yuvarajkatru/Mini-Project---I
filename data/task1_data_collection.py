import requests
import json
import datetime

'''
Task 1 — Fetch Data from API 
'''

list_of_storys_url = 'https://hacker-news.firebaseio.com/v0/topstories.json'
headers = {"User-Agent": "TrendPulse/1.0"}
stories_data = []
date_str = datetime.datetime.now().strftime("%Y%m%d")
file_path = f"trends_{date_str}.json"
category = {
    'technology' : 'AI, software, tech, code, computer, data, cloud, API, GPU, LLM',
    'worldnews' : 'war, government, country, president, election, climate, attack, global',
    'sports' : 'NFL, NBA, FIFA, sport, game, team, player, league, championship',
    'science' : 'research, study, space, physics, biology, discovery, NASA, genome',
    'entertainment' : 'movie, film, music, Netflix, game, book, show, award, streaming'
}

#Api call for get List of stories
def fetchData(url):
    try:
        url = url
        collect_data = requests.get(url, headers=headers)
        collect_data = collect_data.json()
        return collect_data
    except Exception as ex:
        print('Stories Ids not found', ex)

#Extract Category based on story title keys 
def extractKeys(title):
    for type, keyword in category.items():
        for key in keyword.split(','):
            if key in title:
                return type
    return 'Category not avilable connect with Masai Team'

#Api calls for fech each story detials 
def get_story(id):
    try:
        story_url = f'https://hacker-news.firebaseio.com/v0/item/{id}.json'
        story_response = requests.get(story_url, headers= headers)
        story_response = story_response.json()        
        title = story_response.get('title')
        category_type = extractKeys(title)
        news = {
            "post_id": story_response.get('id'),
            "title": story_response.get('title'),
            "category" : category_type,
            "score" : story_response.get('score'),
            "num_comments" : story_response.get('descendants'),
            "author": story_response.get('by'),
            "collected_at" :date_str
        }

        return news

    except Exception as ex:
        print('Story data not found', ex)

#Iterate each story Id
response_data = fetchData(list_of_storys_url)
for story_id in range(0, len(response_data)-495):
    story_id = response_data[story_id]
    story_data = get_story(story_id)
    stories_data.append(story_data)

#Save story details in json format
with open(file_path, 'w') as f:
    f.write(json.dumps(stories_data))
   




        
