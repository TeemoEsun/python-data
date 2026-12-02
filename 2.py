import requests

r = requests.get(
    "https://raw.githubusercontent.com",
    verify=False
)

print(r.status_code)
