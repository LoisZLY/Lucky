from app import app

with app.test_client() as c:
    resp = c.post('/guide', data={'mood':'calm','date':'2025-10-22','weather':'clear','name':'Mei'})
    print('STATUS', resp.status_code)
    text = resp.get_data(as_text=True)
    print(text)
