import matplotlib.pyplot as plt
import pandas as pd
df = pd.read_csv("data/netflix_titles.csv")
df = df.dropna(subset=['type','release_year','rating','duration'])
type_counts = df['type'].value_counts()
plt.figure(figsize=(6,4))
plt.bar(type_counts.index,type_counts.values,color=['skyblue','orange'])
plt.title("number of movies VS TV SHows")
plt.xlabel('type')
plt.ylabel('count')
plt.tight_layout()
plt.savefig('images/movies_vs_tvshows_plot.png',dpi=300, bbox_inches='tight')
plt.show()



rating_counts = df['rating'].value_counts()
plt.pie(rating_counts, labels=rating_counts.index,autopct='%1.1f%%',startangle=90)
plt.title("rating counts")
plt.xlabel('type')
plt.ylabel('count')
plt.tight_layout()
plt.savefig('images/ratingcounts.png',dpi=300, bbox_inches='tight')
plt.show()


movie_df = df[df['type']=='Movie'].copy()
movie_df['duration_int'] = movie_df['duration'].str.replace('min','').astype(int)
plt.hist(movie_df['duration_int'],bins=30,color='purple',edgecolor='black')
plt.title("duration counts")
plt.xlabel('DUration in mins')
plt.ylabel('number of movies')
plt.tight_layout()
plt.savefig('images/movieduration.png',dpi=300, bbox_inches='tight')
plt.show()




release_counts = df['release_year'].value_counts().sort_index()
plt.scatter(release_counts.index,release_counts.values,color='red')
plt.title("releas vs number of shws")
plt.xlabel('release year')
plt.ylabel('number of shows')
plt.tight_layout()
plt.savefig('images/releaseyear.png',dpi=300, bbox_inches='tight')
plt.show()


country_counts = df['country'].value_counts().head(10)
plt.barh(country_counts.index,country_counts.values,color='teal')
plt.title("top 10 countries with most shows")
plt.xlabel('number of shows')
plt.ylabel('country')
plt.tight_layout()
plt.savefig('images/top10countries.png',dpi=300, bbox_inches='tight')
plt.show()

content_by_year = df.groupby(['release_year','type']).size().unstack().fillna(0)

fig, ax = plt.subplots(2, 1, figsize=(8,6))

ax[0].plot(content_by_year.index, content_by_year['Movie'], label='Movies', color='blue')
ax[0].set_title("Movies released per year")
ax[0].set_xlabel('release year')
ax[0].set_ylabel('number of movies')

ax[1].plot(content_by_year.index, content_by_year['TV Show'], label='TV Shows', color='orange')
ax[1].set_title("TV Show released per year")
ax[1].set_xlabel('release year')
ax[1].set_ylabel('number of TV shows')

plt.suptitle("Comparison of Movies and TV Shows Released Per Year")
plt.tight_layout()

plt.savefig('images/movies_vs_tvshows_per_year.png', dpi=300, bbox_inches='tight')
plt.show()