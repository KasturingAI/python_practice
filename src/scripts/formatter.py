import html

raw_code = """
query = {}
fetch_all = coll.find(query,{"address":0,"nums":0,"summary":0}).sort('nums',-1).limit(1)

{'_id': ObjectId('6b2488f062fd3a7f46e581d9'), 'user_id': 4, 'name': 'Santra', 'phone': 9458499306, 'timestamp': datetime.datetime(2026, 12, 18, 1, 14, 24, 640000)}
"""

escaped_code = html.escape(raw_code.strip())
escaped_code = escaped_code.replace('    ','&#9;')
escaped_code = escaped_code.replace('\n','<br/>')
formtted_html = f'<pre><code>{escaped_code}</code></pre>'
print(formtted_html)