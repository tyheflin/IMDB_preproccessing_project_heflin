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

print("Reading ratings CSV...")

df = pd.read_csv(
    r"C:\IMDB_project_heflin\data\ratings_clean.csv",
    nrows=1000
)

records = list(df.itertuples(index=False, name=None))

sql = """
INSERT INTO ratings
(movie_id, average_rating, num_votes)
VALUES (%s, %s, %s)
"""

cursor.executemany(sql, records)

conn.commit()

print(f"{cursor.rowcount} rows inserted.")

cursor.close()
conn.close()

print("Done!")
