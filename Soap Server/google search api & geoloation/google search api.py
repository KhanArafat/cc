import requests

API_KEY = "AIzaSyBwEe3WMhxrCo9hPUIEi-K1VUkdlYd2m-4"
SEARCH_ENGINE_ID = "20776c284895841ab"

search_query = "car"

url = "https://www.googleapis.com/customsearch/v1"

params = {
    'q': search_query,
    'key': API_KEY,
    'cx': SEARCH_ENGINE_ID,
    'fileType': 'pdf'
}

response = requests.get(url, params=params)
results = response.json()['items']

for item in results:
    print(item['link'])