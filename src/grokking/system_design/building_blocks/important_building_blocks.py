from pymongo import MongoClient

def create_client():
    return MongoClient('mongodb://localhost:27017')

def filter():
    with create_client() as client:
        db = client['practice_db']
        collection = db['orders_inventory']
        cursor = collection.find()
        while True:
            try:
                print(next(cursor))
            except StopIteration:
                print('End')
                break

filter()