import pandas as pd
import matplotlib.pyplot as plt

# load the data
df=pd.read_csv('netflix_titles.csv')
# clean Data
df=df.dropna(subset=('type','release_year','rating','country','duration'))
# Bar graph Movies vs TV shows counts
type_counts=df['type'].value_counts()
plt.figure(figsize=(6,4))
plt.bar(type_counts.index,type_counts.values,color=['green','yellow'])
plt.title('Movies VS TV Shows on Netflix')
plt.xlabel('Type')
plt.ylabel('Count')
plt.tight_layout()
plt.savefig('movies_vs_tvshows.png')
# rating counts using pie chart
rating_counts=df['rating'].value_counts()
plt.figure(figsize=(10,8))
plt.pie(rating_counts.values,labels=rating_counts.index,autopct='%1.1f%%',startangle=90,pctdistance=0.75)
plt.title('Percentage of Content Ratings')

plt.savefig('Content_Ratings_pie.png')

# histogram for duration
movie_df=df[df['type']=='Movie'].copy()
movie_df['duration_int']=movie_df['duration'].str.replace('min','').astype(int)
plt.figure(figsize=(8,6))
plt.hist(movie_df['duration_int'],bins=30,color='purple',edgecolor='black')
plt.title('Distribution of movies duration')
plt.xlabel('Duration(minutes)')
plt.ylabel('Number of Movies')
plt.tight_layout()
plt.savefig('movie_duration_histogram.png')

# scatter digram
release_counts=df['release_year'].value_counts().sort_index()
plt.figure(figsize=(10,6))
plt.scatter(release_counts.index,release_counts.values,color='red')
plt.title('Release year Vs Number of Shows')
plt.xlabel('Release year')
plt.ylabel('Number of Shows')
plt.tight_layout()
plt.savefig('release_year_scatterdiagram.png')

# horizantal bar chart
country_counts=df['country'].value_counts().head(10)
plt.figure(figsize=(8,6))
plt.barh(country_counts.index,country_counts.values,color='teal')
plt.title('Top 10 Countries by Number of Shows')
plt.xlabel('Number of Shows')
plt.ylabel('Country')
plt.tight_layout()
plt.savefig('top10_countries.png')

content_by_year=df.groupby(['release_year','type']).size().unstack().fillna(0)
fig,ax=plt.subplots(1,2, figsize=(12,5))

ax[0].plot(content_by_year.index,content_by_year['Movie'],color='orange')
ax[0].set_title('Movies Released per year')
ax[0].set_xlabel('Year')
ax[0].set_ylabel('Nuber of Movies')


ax[1].plot(content_by_year.index,content_by_year['TV Show'],color='blue')
ax[1].set_title('TV-Shows Released per year')
ax[1].set_xlabel('Year')
ax[1].set_ylabel('Number of TV-Shows')

fig.suptitle('Comparison of Movies and TV Shows released Over years')

plt.tight_layout()
plt.savefig('movies_tv_shows_comparison.png')
