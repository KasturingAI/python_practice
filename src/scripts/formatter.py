import html

raw_code = """
query = {
    "nums":{"$all":[6]}
}
fetch_all = coll.find(query)
        
{'_id': ObjectId('6b23f41b72f79849d801e005'), 'user_id': 2, 'name': 'Alice', 'phone': 9458499304, 'address': {'street': 'Wallstreet', 'city': 'Newyork', 'country': 'USA'}, 'timestamp': datetime.datetime(2026, 12, 17, 14, 39, 23, 217000), 'nums': [6, 7, 8]}
{'_id': ObjectId('6b23f41b72f79849d801e006'), 'user_id': 3, 'name': 'Mary', 'phone': 9458499305, 'address': {'street': 'Wallstreet', 'city': 'Newyork', 'country': 'USA'}, 'timestamp': datetime.datetime(2026, 12, 17, 14, 39, 23, 217000), 'nums': [6, 7]}
{'_id': ObjectId('6b23f41b72f79849d801e007'), 'user_id': 3, 'name': 'Mary', 'phone': 9458499305, 'address': {'street': 'Wallstreet', 'city': 'Newyork', 'country': 'USA'}, 'timestamp': datetime.datetime(2026, 12, 17, 14, 39, 23, 217000), 'nums': [6]}
"""

escaped_code = html.escape(raw_code.strip())
escaped_code = escaped_code.replace('    ','&#9;')
escaped_code = escaped_code.replace('\n','<br/>')
formtted_html = f'<pre><code>{escaped_code}</code></pre>'
print(formtted_html)