import requests

r = requests.get(
    "https://www.google.com",
    verify=False
)

print(r.status_code)
