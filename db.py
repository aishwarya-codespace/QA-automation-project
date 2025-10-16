import mysql.connector
from config import *

# Connect to database
db = mysql.connector.connect(
    host=MYSQL_HOST,
    user=MYSQL_USER,
    password=MYSQL_PASSWORD,
    database=MYSQL_DB
)

cursor = db.cursor(dictionary=True)  # dictionary=True to get results as dict
