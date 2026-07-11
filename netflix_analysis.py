# ==========================
# Import Libraries
# ==========================

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


# ==========================
# Load Dataset
# ==========================

df = pd.read_csv("dataset/netflix_titles.csv")


# ==========================
# Basic Data Exploration
# ==========================

'''print(df.head())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.isnull().sum())
print(df.describe())'''

#print(df["type"].value_counts())


'''sns.countplot(data = df , x = "type")
plt.xlabel("Content Type")
plt.ylabel("Count")
plt.title("Movies vs TV Shows on Netflix")
plt.savefig("graphs/movies_vs_tvshows.png")
plt.show()'''
# Insight:
# Netflix has 6,131 Movies and 2,676 TV Shows.
# Movies are available in much higher numbers than TV Shows.

'''sns.countplot(data = df, x = "rating")
plt.xlabel("Rating")
plt.ylabel("Count")
plt.title("Distribution of Netflix Content Ratings")
plt.savefig("graphs/rating_distribution.png")
plt.show()'''
# Insight:
# TV-MA is the most common content rating on Netflix.
# TV-14 is the second most common rating.
# G-rated content is available in very small numbers.

'''top_country = df["country"].value_counts().head(10)
plt.figure(figsize=(10,6))
plt.bar(top_country.index,top_country.values,color="skyblue")
plt.xlabel("Country")
plt.ylabel("Number of titles")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/country_title.png")
plt.show()''' 
# Insight:
# The United States has the highest number of Netflix titles (2818).
# India has the second highest number of titles (972).
# The United States has nearly three times more Netflix titles than India.

#print(df["listed_in"][1].strip().split(","))
'''df["listed_in"] = df["listed_in"].str.split(",")
df = df.explode("listed_in")
df["listed_in"] = df["listed_in"].str.strip()

top_genres = df["listed_in"].value_counts().head(10)
plt.figure(figsize=(10,6))
plt.bar(top_genres.index,top_genres.values,color="purple")
plt.xlabel("Genre")
plt.ylabel("Number of Titles")
plt.title("Top 10 Netflix Genres")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("graphs/top_genres.png")
plt.show()'''

# Insight:
# International Movies is the most common genre on Netflix with 2752 titles.
# Dramas and Comedies are the second and third most popular genres.
# Netflix offers a large variety of international and drama-based content.

'''release_year = df["release_year"].value_counts().sort_index()
plt.figure(figsize=(10,6))
plt.plot(release_year.index,release_year.values,color="blue",marker="o")
plt.title("Netflix Content Released Over the Years")
plt.xlabel("Release Year")
plt.ylabel("Number of title")
plt.grid(True)
plt.tight_layout()
plt.savefig("graphs/release_year_trend.png")
plt.show()'''

# Insight:
# Netflix content releases increased rapidly from 2015 to 2018.
# The highest number of titles was released in 2018 (1147).
# After 2018, the number of releases gradually declined.

top_directors = df["director"].dropna().value_counts().head(10)
plt.figure(figsize=(10,6))
plt.bar(top_directors.index, top_directors.values, color="teal")
plt.xlabel("Director")
plt.ylabel("Number of Titles")
plt.title("Top 10 Directors on Netflix")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("graphs/top_directors.png")
plt.show()
