from datetime import datetime, timezone

from pymongo import MongoClient,InsertOne, UpdateOne, UpdateMany, DeleteOne, DeleteMany

def create_client():
    return MongoClient('mongodb://127.0.0.1:27017')

def bulk_operation():
    with create_client() as client:
        db = client['audit']
        db.drop_collection('logger')
        coll = db.create_collection('logger',capped=True,max=1000,size=32000)
        try:
            operations = [
                InsertOne({'user_id':1,'name':'John',"department":"Data Science",'runnable':['Python','Java','Angular','SQL'],"timestamp":datetime.now(timezone.utc),"rate":40}),
                InsertOne({'user_id':2,'name':'Annie',"department":"Data Science",'runnable':['Python','Java','Angular','SQL'],"timestamp":datetime.now(timezone.utc),"rate":400}),
                InsertOne({'user_id':3,'name':'Martha',"department":"Data Science",'runnable':['Python','Angular','SQL'],"timestamp":datetime.now(timezone.utc),"rate":20}),
                InsertOne({'user_id':4,'name':'Ferry',"department":"AI and ML",'runnable':['Python','Cython','R','SQL'],"timestamp":datetime.now(timezone.utc),"rate":49}),
                InsertOne({'user_id':5,'name':'Roger',"department":"AI and ML",'runnable':['Ruby','SQL','C++','C'],"timestamp":datetime.now(timezone.utc),"rate":34}),
                UpdateOne({"user_id":{"$eq":1}},{"$set":{"rate":56}}),
                UpdateOne({"user_id":{"$eq":1}},{"$set":{"rate":56}}),
                UpdateMany({"user_id":{"$in":[1,3]}},{"$set":{"rate":56}}),
                DeleteOne({"user_id":{"$eq":1}}),
                DeleteMany({"user_id":{"$in":[2,3]}}),
                InsertOne({'user_id':2,'name':'Annie',"department":"Data Science",'runnable':['Python','Java','Angular','SQL'],"timestamp":datetime.now(timezone.utc),"rate":400}),
                InsertOne({'user_id':3,'name':'Martha',"department":"Data Science",'runnable':['Python','Angular','SQL'],"timestamp":datetime.now(timezone.utc),"rate":20})
            ]

            coll.bulk_write(operations)
            ## Count the Users using Python
            pipeline =  [
                {"$match":{"runnable":{"$eq":"Python"}}},
                {"$group":{"_id":"$department","total_users":{"$sum":"$user_id"},"total_rate":{"$sum":"$rate"},"max_rate":{"$max":"$rate"}}}
            ]

            cursor = coll.aggregate(pipeline)
            while True:
                try:
                    print(next(cursor))
                except StopIteration:
                    break
        except Exception as e:
            print(f"Exception Occurred {e}")



bulk_operation()