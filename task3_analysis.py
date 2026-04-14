import pandas as pd

'''
the Question is 
Which story has the most comments? Print its title and comment count.
but expected output is different 
Which Category has more stories, comments and title
'''

try:
    df = pd.read_csv('data/trends_clean.csv')
    print(df.head())
    print(f"Shape: {df.shape}")
    print(f"Average score: {df['score'].mean():.3f}")
    print(f"Average comments: {df['num_comments'].mean():.0f}")

    #the mean, median, and standard deviation of score
    mean_score = df['score'].mean()
    median_score = df['score'].median()
    std_score = df['score'].std()
    print(f"Mean score : {mean_score:.3f}")
    print(f"Median score : {median_score:.2f}")
    print(f"Standard deviation of score : {std_score:.3f}")

    # the highest score and lowest score
    print(f"The Highest score : {df['score'].max()} and The Lowest score is : {df['score'].min()} ")
    #Which category has the most stories
    category_count = df['category'].value_counts()
    print(f"The Category with most stories : {category_count.idxmax()}")
    #Which story has the most comments? Print its title and comment count.
    max_comments = df.loc[df['num_comments'].idxmax()]
    print(f"Max Comment Title : {max_comments['title']}")
    print(f"Max comment count : {max_comments['num_comments']}")

    # Engagement column
    df['engagement'] = df['num_comments'] / (df['score'] + 1)

    # Average score
    avg_score = df['score'].mean()

    # is_popular column
    df['is_popular'] = df['score'] > avg_score
    # save file with new columns
    df.to_csv('data/trends_analysed.csv', index=False)

except Exception as e:
    print(e)
