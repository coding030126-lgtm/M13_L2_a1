#### **1. Import Database**
"""

# Import file from your system
from google.colab import files
file = files.upload()

"""#### **2. Connect with SQLite Database**"""

# Connect with sqlite database
# Import necessary libraries
import sqlite3

database = 'database.sqlite'

conn = sqlite3.connect(database)
print('Opened data successfully')



# Read SQL query for getting all the tables of database into a dataframe
import pandas as pd
tables = pd.read_sql("""SELECT * 
                    FROM sqlite_master
                    WHERE type='table';""", conn)
tables

# Read all the colums of the table from the database into dataframe
teams = pd.read_sql("""SELECT *
    FROM Player_Match;""", conn)

teams

# Read multiple columns of the table
teams = pd.read_sql("""SELECT Match_Id, Player_Id 
FROM Player_Match;""", conn)

teams

# Read Table from the database into dataframe
matches = pd.read_sql("""SELECT *
                        FROM Match;""", conn)

# Print Table info
matches.info()