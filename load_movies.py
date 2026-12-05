import pandas as pd
import mysql.connector

print("Connecting to MySQL...")

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Th122715!",
    database="imdb_project"
)

cursor = conn.cursor()

print("Reading CSV...")

df = pd.read_csv(
    r"C:\IMDB_project_heflin\data\movies_clean.csv",
    nrows=100000
)

print("Preparing records...")

records = list(df.itertuples(index=False, name=None))

sql = """
INSERT INTO movies
(movie_id, title, release_year, genres)
VALUES (%s, %s, %s, %s)
"""

print("Inserting data...")

cursor.executemany(sql, records)

conn.commit()

print(f"{cursor.rowcount} rows inserted.")

cursor.close()
conn.close()

print("Done!")
