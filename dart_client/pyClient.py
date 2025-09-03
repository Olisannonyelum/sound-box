import requests

endpoint = 'http://127.0.0.1:8000/music/upload_collection/'
name = {'name':'olisa'}

respond = requests.post(endpoint, data={'the':f"{name}"})
print(respond.json())
