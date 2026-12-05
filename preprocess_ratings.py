import pandas as pd

print("Loading ratings data...")

df = pd.read_csv(
    r"C:\IMDB_project_heflin\data\title.ratings.tsv",
    sep="\t"
)

ratings = df[[
    "tconst",
    "averageRating",
    "numVotes"
]]

ratings.columns = [
    "movie_id",
    "average_rating",
    "num_votes"
]

print(ratings.head())

ratings.to_csv(
    r"C:\IMDB_project_heflin\data\ratings_clean.csv",
    index=False
)

print("ratings_clean.csv created")
