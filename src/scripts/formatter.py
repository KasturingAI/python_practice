import html

raw_code = """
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
        fetch_all = coll.find_one({'user_id':1})
        all_users = []
        print(all_users.append(fetch_all))
        print(f'Row inserted with payload:\n{all_users}')
        coll.drop()

create_capped_collection()


Row inserted with payload:
[{'_id': ObjectId('6b23580460a8c1509e3d4cab'), 'user_id': 1, 'name': 'John', 'phone': 9458499303, 'address': {'street': 'Wallstreet', 'city': 'Newyork', 'country': 'USA'}, 'timestamp': datetime.datetime(2026, 12, 17, 3, 33, 24, 441000)}]
"""

escaped_code = html.escape(raw_code.strip())
escaped_code = escaped_code.replace('    ','&#9;')
escaped_code = escaped_code.replace('\n','<br/>')
formtted_html = f'<pre><code>{escaped_code}</code></pre>'
print(formtted_html)