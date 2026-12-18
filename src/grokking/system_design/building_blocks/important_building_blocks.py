import re
from datetime import datetime,timezone
from pymongo import MongoClient

def create_client():
    return MongoClient('mongodb://127.0.0.1:27017')

def create_capped_collection():
    with create_client() as client:
        db = client['log']
        db.drop_collection('logger')
        coll = db.create_collection('logger',capped=True,size=2046,max=10)
        #coll.create_index({"name":"text"})
        users = [
            {'user_id':1,"name":'John Doe',"phone":9458499303,"address":{"street":"Wallstreet","city":"Newyork","country":"USA"},"timestamp":datetime.now(timezone.utc),"nums":[1,2], "summary":"This is summary field"},
            {'user_id':2,"name":'Alice',"phone":9458499304,"address":{"street":"Wallstreet","city":"Newyork","country":"USA"},"timestamp":datetime.now(timezone.utc),"nums":[3,4,5]},
            {'user_id':2,"name":'Alice',"phone":9458499304,"address":{"street":"Wallstreet","city":"Newyork","country":"USA"},"timestamp":datetime.now(timezone.utc),"nums":[6,7,8]},
            {'user_id':3,"name":'Mary',"phone":9458499305,"address":{"street":"Wallstreet","city":"Newyork","country":"USA"},"timestamp":datetime.now(timezone.utc),"nums":[6,7]},
            {'user_id':3,"name":'Mary',"phone":9458499305,"address":{"street":"Wallstreet","city":"Newyork","country":"USA"},"timestamp":datetime.now(timezone.utc),"nums":[6]},
            {'user_id':4,"name":'Santra',"phone":9458499306,"address":{"street":"Wallstreet","city":"Newyork","country":"USA"},"timestamp":datetime.now(timezone.utc),"nums":[8,9]},
            {'user_id':5,"name":'Santra',"phone":9458499306,"address":{"street":"Wallstreet","city":"Newyork","country":"USA"},"timestamp":datetime.now(timezone.utc),"nums":9}
        ]
        coll.insert_many(users)

        query = {}
        fetch_all = coll.find(query,{"address":0,"nums":0,"summary":0}).sort('nums',-1).limit(1)
        while True:
            try:
                print(next(fetch_all))
            except StopIteration:
                print('End of Document')
                break

        coll.drop()

create_capped_collection()