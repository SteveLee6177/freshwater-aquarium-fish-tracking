from pymongo.mongo_client import MongoClient
from pymongo.server_api import ServerApi
from dotenv import load_dotenv
import os 
import getpass

load_dotenv()

MONGO_USER=os.environ.get('MONGO_USER')
MONGO_PASS=os.environ.get('MONGO_PASS')

# prompt user for username and password if not defined in .env
if not MONGO_USER:
    MONGO_USER = input('MongoDB username: ')
if not MONGO_PASS:
    MONGO_PASS = getpass.getpass()


def connect_mongo():
    uri = f"mongodb+srv://{MONGO_USER}:{MONGO_PASS}@dsc333.cck0xp0.mongodb.net/?retryWrites=true&w=majority&appName=dsc333"
    # Create a new client and connect to the server
    client = MongoClient(uri, server_api=ServerApi('1'))

    # Send a ping to confirm a successful connection
    try:
        client.admin.command('ping')
        print("Pinged your deployment. You successfully connected to MongoDB!")
    except Exception as e:
        print(e)

    return client

def insert_fish(client, fish_data):
    # Get the database and collection
    db = client["fishes"]
    collection = db["fish"]

    # Insert the fish data into the collection
    result = collection.insert_many(fish_data)
    print(f"Inserted {len(result.inserted_ids)} fish records into the database.")
    #Close connection to the database
    client.close()
    return

def insert_fish_single(client, fish_data, db_name, collection_name):
    db = client[db_name]
    collection = db[collection_name]

    result = collection.insert_one(fish_data)
    print(f"Inserted fish record into the database with ID: {result.inserted_id}")
    return
    
def video_query(db, vid_name, frame=None, confidence_lt=None, confidence_gt=None):
    collection = db['fish']

    query_filter = {"video_name": vid_name}

    if frame is not None:
        query_filter["frame"] = frame

    if confidence_lt is not None or confidence_gt is not None:
        confidence_filter = {}

        if confidence_lt is not None:
            confidence_filter["$lt"] = confidence_lt

        if confidence_gt is not None:
            confidence_filter["$gt"] = confidence_gt

        query_filter["confidence"] = confidence_filter

    print(f"Executing Query: {query_filter}")
    results = collection.find(query_filter, {"_id":0})
    return list(results)

def close_mongo(client):
    #Close mongoDB
    client.close()
    return