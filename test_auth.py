import requests

URL = "http://127.0.0.1:8000/resume"


TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOjIsImV4cCI6MTc3MDA2MjE2NH0.8t68mhh2SdFA_2iOgITS7-NnC7IHk_sx5E9K7mrJrxc"
headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json"
}

payload = {
    "content": "Fresh test after clean restart"
}

response = requests.post(URL, json=payload, headers=headers)

print("Status:", response.status_code)
print("Response:", response.text)
