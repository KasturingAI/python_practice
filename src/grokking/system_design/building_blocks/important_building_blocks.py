from datetime import datetime,timezone
from pymongo import MongoClient

def create_client():
    return MongoClient('mongodb://127.0.0.1:27017')

def create_capped_collection():
    with create_client() as client:
        db = client['log']
        coll = db.create_collection('logger',capped=True,size=1024,max=10)
        users = [
            {'user_id':1,"name":'John',"phone":9458499303,"address":{"street":"Wallstreet","city":"Newyork","country":"USA"},"timestamp":datetime.now(timezone.utc)},
            {'user_id':2,"name":'Alice',"phone":9458499304,"address":{"street":"Wallstreet","city":"Newyork","country":"USA"},"timestamp":datetime.now(timezone.utc)},
            {'user_id':3,"name":'Mary',"phone":9458499305,"address":{"street":"Wallstreet","city":"Newyork","country":"USA"},"timestamp":datetime.now(timezone.utc)},
            {'user_id':4,"name":'Santra',"phone":9458499306,"address":{"street":"Wallstreet","city":"Newyork","country":"USA"},"timestamp":datetime.now(timezone.utc)}
        ]
        cursor = coll.insert_many(users)
        fetch_all = coll.find({})
        all_users = []
        while True:
            try:
                all_users.append(next(fetch_all))
            except StopIteration:
                break
        print(f'Row inserted with payload:\n{all_users}')
        coll.drop()

create_capped_collection()