from pymongo import MongoClient,InsertOne, UpdateOne, UpdateMany, DeleteOne, DeleteMany

def create_client():
    return MongoClient('mongodb://127.0.0.1:27017')

def bulk_operation():
    pass

bulk_operation()