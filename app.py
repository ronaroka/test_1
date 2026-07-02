

import os
from pymongo import MongoClient
#from pymongo.server_api import ServerApi
from dotenv import load_dotenv

mongo_uri = "mongodb+srv://ronarokafreelance_db_user:s1pGU9TFkzC6r3ib@clusteri2.jaunz5r.mongodb.net/?appName=Clusteri2"

load_dotenv()
uri=os.getenv('mongo_uri')

# Create a new client and connect to the server
client = MongoClient(uri, server_api=ServerApi('1'))

# Send a ping to confirm a successful connection
try:
    client.admin.command('ping')
    print("Pinged your deployment. You successfully connected to MongoDB!")
except Exception as e:
    print(e)