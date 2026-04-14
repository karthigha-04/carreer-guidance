import requests

url = "http://127.0.0.1:5000/career"

data = {
    "skills": "Python",
    "interests": "AI"
}

response = requests.post(url, json=data)
print(response.text)