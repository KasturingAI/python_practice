import html

raw_code = """
query = {"user_id":{"$in":[1,2,4,6]}}
fetch_all = coll.find(query,{"nums":1})
    while True:
        try:
            print(next(fetch_all))
        except StopIteration:
            break
fetch_all = coll.update_many(query,{"$push": {"nums":{"$each":[1,2]}}})
print(fetch_all)
fetch_all = coll.find(query,{"nums":1})

{'_id': ObjectId('6b24da1bfdc445c67bc6557c'), 'nums': [1, 2]}
{'_id': ObjectId('6b24da1bfdc445c67bc6557d'), 'nums': [3, 4, 5]}
{'_id': ObjectId('6b24da1bfdc445c67bc6557e'), 'nums': [6, 7, 8]}
{'_id': ObjectId('6b24da1bfdc445c67bc65581'), 'nums': [8, 9]}
UpdateResult({'n': 4, 'nModified': 4, 'ok': 1.0, 'updatedExisting': True}, acknowledged=True)
{'_id': ObjectId('6b24da1bfdc445c67bc6557c'), 'nums': [1, 2, 1, 2]}
{'_id': ObjectId('6b24da1bfdc445c67bc6557d'), 'nums': [3, 4, 5, 1, 2]}
{'_id': ObjectId('6b24da1bfdc445c67bc6557e'), 'nums': [6, 7, 8, 1, 2]}
{'_id': ObjectId('6b24da1bfdc445c67bc65581'), 'nums': [8, 9, 1, 2]}

"""

escaped_code = html.escape(raw_code.strip())
escaped_code = escaped_code.replace('    ','&#9;')
escaped_code = escaped_code.replace('\n','<br/>')
formtted_html = f'<pre><code>{escaped_code}</code></pre>'
print(formtted_html)