# IMDB Data Preprocessing Final Project Heflin

### 

### Overview



My project shows the preprocessing ability of an IMDb dataset and was loaded into a MySQL relational database using Python



### Dataset



IMDb:



* title.basics.tsv
* title.ratings.tsv



https://www.imdb.com/interfaces/



### Schema



##### Movies

* movie\_id
* title
* release\_year
* genres



##### Ratings



* movie\_id
* average\_rating
* num\_votes



##### Tools



* Python
* Pandas
* MySQL Workbench



### 

### My Process

* download IMDb's TSV files
* use Python to preprocess the data
* TSV to CSV
* import to SQL
* create tables
* Execute queries



##### Queries

* movie ratings
* most voted movies
* summary query





#### Samples



Summary query



SELECT

&#x09;COUNT(\*) AS total\_movies,

&#x09;AVG(average\_rating) AS average\_rating,

&#x09;MAX(average\_rating) AS highest\_rating,

&#x09;MIN(average\_rating) AS lowest\_rating

FROM ratings;



My VIEW



CREATE VIEW movie\_ratings AS

SELECT

&#x09;m.movie\_id,

&#x09;m.title,

&#x09;m.release\_year,

&#x09;r.average\_ratings,

&#x09;r.num\_votes

FROM movies m

JOIN ratings r

ON m.movie\_id = r.movie\_id;







### Sources

https://pandas.pydata.org/docs/reference/api/pandas.read\_csv.html

https://dev.mysql.com/doc/connector-python/en/

https://data.imdb.com/documentation/

https://dev.mysql.com/doc/



#### Author



tyheflin







