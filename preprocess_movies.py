import pandas as pd

print("Loading IMDb data...")

df = pd.read_csv(
    r"C:\IMDB_project_heflin\data\title.basics.tsv",
    sep="\t",
    low_memory=False
)

movies = df[[
    "tconst",
    "primaryTitle",
    "startYear",
    "genres"
]]

movies.columns = [
    "movie_id",
    "title",
    "release_year",
    "genres"
]

print(movies.head())

movies.to_csv(
    r"C:\IMDB_project_heflin\data\movies_clean.csv",
    index=False
)

print("movies_clean.csv created")
