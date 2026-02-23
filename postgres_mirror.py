import os
import psycopg2
from dotenv import load_dotenv
#import requests, re, zipcodes

#from helper_functions import (
#    minimum_date,
#    execute_query, execute_read_query)

# Load .env file
load_dotenv()
api_token = os.getenv("API_TOKEN")
update_tags_and_counties_for_recently_changed_volunteers_only = os.getenv("UPDATE_RECENT_ONLY")  #defaults to true

# Start REST API session
#session = requests.Session()

# Authentication details
url_root = 'https://actionnetwork.org/api/v2/'
headers = {"Content-Type": "application/json",
           "OSDI-API-Token": api_token}

# Set up database connection
pg_connection = psycopg2.connect(database="defaultdb", user="ubuntu", password="p0t1uck", host="a432532-akamai-prod-700932-default.g2a.akamaidb.net", port="14037")
pg_cursor = pg_connection.cursor()
pg_cursor.execute("SELECT version();")
record = pg_cursor.fetchall()
print(record)