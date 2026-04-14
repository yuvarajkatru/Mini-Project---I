import pandas as pd
import numpy as np

#Read json file
story_data = pd.read_json('data/trends_20260414.json')
#Remove duplicate post_ids
print(len(story_data))
story_data = story_data.drop_duplicates(subset= ['post_id'])
print(f'After removing duplicates : {len(story_data)}')
#remove null values records
story_data = story_data.dropna(subset=['post_id', 'title', 'score'])
print(f'After removing nulls : {len(story_data)}')
#Convert score column datatype to int
story_data['score'] = pd.to_numeric(story_data['score'], errors='coerce')
#Convert num_comments column datatype to int
story_data['num_comments'] = pd.to_numeric(story_data['num_comments'], errors='coerce').fillna(0).astype(int)
#Remove score lessthen 5
story_data = story_data[story_data['score']>5]
print(f'After removing low scores: {len(story_data)}')
print()
#Remove white spaces
story_data['title'] = story_data['title'].str.strip()
print(f'Saved {len(story_data)} rows to data/trends_clean.csv')

story_data.to_csv('data/trends_clean.csv', index=False)

print("\nStories per category:")
print(story_data['category'].value_counts())
