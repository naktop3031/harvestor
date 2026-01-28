import os
from dotenv import load_dotenv

load_dotenv()

import certifi
from pymongo import MongoClient

connection_string = os.getenv('MONGO_CONNECTION')
database_name = os.getenv('MONGO_DATABASE')

client = MongoClient(connection_string, tlsCAFile=certifi.where())
db = client[database_name]

activityDB = db["activity"]
userDB = db["user"]
photoDB = db["photo"]
statisticsDB = db["statistics"]
divisionsDB = db["divisions"]
shippingsDB = db["shipping"]