import requests
while True:
    response = requests.get("https://www.google.com/")
    print(f'Status: {response.status_code}')