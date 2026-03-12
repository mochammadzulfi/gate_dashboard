import requests

url = "http://127.0.0.1:8000/api/scan/"

data = {
    "serial": "TCL00200",
    "status": "VALID"
}

response = requests.post(url, json=data)

print(response.json())