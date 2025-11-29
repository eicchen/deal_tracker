import requests
import os

API_KEY = os.getenv('BESTBUY_API_KEY')
BASE_URL = 'https://api.bestbuy.com/v1'

response = requests.get(
    f'{BASE_URL}/products/8880044.json',
    params={'apiKey': API_KEY, 'format': 'json'}
)

print(f'Status: {response.status_code}')
print(f'Rate Limit Remaining: {response.headers.get("X-RateLimit-Remaining", "N/A")}')
print(f'Response: {response.json() if response.ok else response.text}')