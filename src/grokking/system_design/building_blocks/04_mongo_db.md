### Creating a database
```python
from pymongo import MongoClient

client = MongoClient('mongodb://localhost:27017')
db = client['audit']
collection = db['person']

collection.insert_one({'user_name':"Rohit Raj","age":34})
print(collection.find_one({"user_name":"Rohit Raj"}))
client.close()
"""
O/P:
{'_id': ObjectId('6b226f8186aa27fe808991ff'), 'user_name': 'Rohit Raj', 'age': 34}
"""
```
### Creating a Collection
There are two different types of Collections:
- Capped Collection → That alloys the maximum number of defined documets to be inserted into a collection, if more than that is inserted, then the older one gets replaced with the new documents.
- Time-series collection → Is a type of collection that is used to store the sequences of measurements over the period of time.

**Capped Collection**
```python
from pymongo import MongoClient

def create_collection():
    with MongoClient('mongodb://localhost:27017') as client:
        db = client['audit']
        coll = db.create_collection('log',capped=True,size=1024,max=10)
        users = [{'user_id':1},{'user_id':2},{'user_id':2},{'user_id':4},{'user_id':5},{'user_id':6},{'user_id':7},{'user_id':8},{'user_id':9},{'user_id':10},{'user_id':11},{'user_id':12}]
        coll.insert_many(users)
        for row in coll.find():
            print(row)

create_collection()
"""
O/P:
{'_id': ObjectId('6b22859bde487a5a25f4e0b2'), 'user_id': 2}
{'_id': ObjectId('6b22859bde487a5a25f4e0b3'), 'user_id': 4}
{'_id': ObjectId('6b22859bde487a5a25f4e0b4'), 'user_id': 5}
{'_id': ObjectId('6b22859bde487a5a25f4e0b5'), 'user_id': 6}
{'_id': ObjectId('6b22859bde487a5a25f4e0b6'), 'user_id': 7}
{'_id': ObjectId('6b22859bde487a5a25f4e0b7'), 'user_id': 8}
{'_id': ObjectId('6b22859bde487a5a25f4e0b8'), 'user_id': 9}
{'_id': ObjectId('6b22859bde487a5a25f4e0b9'), 'user_id': 10}
{'_id': ObjectId('6b22859bde487a5a25f4e0ba'), 'user_id': 11}
{'_id': ObjectId('6b22859bde487a5a25f4e0bb'), 'user_id': 12}

IMPORTANT TO NOTE THAT {user_id:1} -> got deleted as the max is defined as 10.
"""

```
 **Time-Series Collection**
 ```python
import datetime
import time

from pymongo import MongoClient

def create_collection():
    with MongoClient('mongodb://localhost:27017') as client:
        db = client['audit']
        coll = db.create_collection('log_time_5',timeseries={
            "timeField": "timestamp",
            "metaField":"metadatafield",
            "granularity":"hours"
        },expireAfterSeconds=10)
        users = [{'user_id':1,'timestamp':datetime.datetime.now(datetime.timezone.utc)},{'user_id':2,'timestamp':datetime.datetime.now(datetime.timezone.utc)}]
        coll.insert_many(users)

        cursor = coll.find()
        while True:
            try:
                print(next(cursor))
            except StopIteration:
                print('No Elements')
                break
        print('Going to Sleep...')
        time.sleep(12)
        print('Sleep Completed... Checking for Records')
        while True:
            try:
                print(next(cursor))
            except StopIteration:
                print('No Elements')
                break
        client.close()


create_collection()

"""
O/P:
{'timestamp': datetime.datetime(2026, 12, 16, 12, 48, 29, 783000), '_id': ObjectId('6b22889dba0905cb01575d17'), 'user_id': 1}
{'timestamp': datetime.datetime(2026, 12, 16, 12, 48, 29, 783000), '_id': ObjectId('6b22889dba0905cb01575d18'), 'user_id': 2}
No Elements
Going to Sleep...
Sleep Completed... Checking for Records
No Elements
"""
```

***Dropping a Collection**
```python
from  pymongo import MongoClient

def collection():
    with MongoClient('mongodb://localhost:27017') as client:
        db = client['xyz']
        collection = db.create_collection('abc',timeseries={"timeField":"timestamp"}, expiryAfterSeconds=10)
        """
        Perform the operation
        """
        collection.drop()
        client.close()
```

**Dropping Many Collections**
```python
from pymongo import MongoClient
import json

def create_db():
    with MongoClient('mongodb://127.0.0.1:27017') as client:
        db = client['audit']
        cursor = db.list_collections()
        while True:
            try:
                coll_name = next(cursor)['name']
                print(coll_name)
                if 'system.' in coll_name:
                    continue
                #db.drop_collection(coll_name)

            except StopIteration:
                break
            except ValueError:
                continue


create_db()
``` 
### Operations in Mongo DB
DB = `practice_db`
Collections = `orders_inventory`
