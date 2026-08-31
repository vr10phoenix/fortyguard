import os
import requests
import pandas as pd

API_KEY = os.getenv("FORTYGUARD_API_KEY", "acaf16f3b31981938011e8f869bab1bb")

# Documented endpoint with Title Case and URL encoding
URL = "https://api.fortyguard.com/v1/Environmental%20Parameters"

headers = {
    "api-key": API_KEY,
    "Content-Type": "application/json"
}

# 24-hour test window for Phoenix, AZ
params = {
    "latitude": 33.4484,
    "longitude": -112.0740,
    "start_time": "2024-07-01T00:00:00Z",
    "end_time": "2024-07-02T00:00:00Z"
}

print(f"Querying {URL}...")
response = requests.get(URL, headers=headers, params=params, timeout=20)

print(f"Status Code: {response.status_code}")
if response.status_code == 200:
    data = response.json()
    print("Success! Data preview:\n", data)
else:
    print("Error Response:\n", response.text)