import pandas as pd
import os 
import matplotlib.pyplot as plt

#configurations
os.makedirs("output", exist_ok=True)
try:
    df = pd.read_csv('data/trends_analysed.csv')

    #Get top 10 stories by score
    top_stories = df.sort_values(by='score', ascending=False).head(10)

    #Shorten titles to 50 characters
    top_stories['short_title'] = top_stories['title'].apply(
        lambda x: x[:50] + '...' if len(x) > 50 else x
    )

    #Create horizontal bar chart
    plt.figure()
    plt.barh(top_stories['short_title'], top_stories['score'])
    #Labels and title
    plt.xlabel('Score')
    plt.ylabel('Story Title')
    plt.title('Top 10 Stories by Score')
    #Invert y-axis (highest score on top)
    plt.gca().invert_yaxis()
    #Save chart
    plt.savefig('output/chart1_top_stories.png')

    # Count stories per category
    category_counts = df['category'].value_counts()
    # Define colors (one per category)
    colors = ['red', 'blue', 'green', 'orange', 'purple']
    # Create bar chart
    plt.figure()
    plt.bar(category_counts.index, category_counts.values, color=colors)
    # Labels and title
    plt.xlabel('Category')
    plt.ylabel('Number of Stories')
    plt.title('Number of Stories per Category')
    # Rotate x-axis labels
    plt.xticks(rotation=45)
    # Save chart
    plt.savefig('output/chart2_categories.png')


    popular = df[df['is_popular'] == True]
    not_popular = df[df['is_popular'] == False]

    # Create scatter plot
    plt.figure()
    plt.scatter(popular['score'], popular['num_comments'], label='Popular')
    plt.scatter(not_popular['score'], not_popular['num_comments'], label='Not Popular')
    # Labels and title
    plt.xlabel('Score')
    plt.ylabel('Number of Comments')
    plt.title('Score vs Comments')
    # Legend
    plt.legend()
    # Save chart
    plt.savefig('output/chart3_scatter.png')

    fig, axes = plt.subplots(1, 3, figsize=(18, 6))

    axes[0].barh(top_stories['short_title'], top_stories['score'])
    axes[0].set_title('Top 10 Stories')
    axes[0].set_xlabel('Score')
    axes[0].set_ylabel('Title')
    axes[0].invert_yaxis()
    #Stories per Category
    category_counts = df['category'].value_counts()
    colors = ['red', 'blue', 'green', 'orange', 'purple']

    axes[1].bar(category_counts.index, category_counts.values, color=colors)
    axes[1].set_title('Stories per Category')
    axes[1].set_xlabel('Category')
    axes[1].set_ylabel('Count')
    axes[1].tick_params(axis='x', rotation=45)
    #Scatter Plot
    popular = df[df['is_popular'] == True]
    not_popular = df[df['is_popular'] == False]

    axes[2].scatter(popular['score'], popular['num_comments'], label='Popular')
    axes[2].scatter(not_popular['score'], not_popular['num_comments'], label='Not Popular')

    axes[2].set_title('Score vs Comments')
    axes[2].set_xlabel('Score')
    axes[2].set_ylabel('Comments')
    axes[2].legend()

    plt.suptitle('TrendPulse Dashboard')
    # Adjust layout
    plt.tight_layout()
    # Save dashboard
    plt.savefig('output/dashboard.png')
except Exception as e:
    print(e)



