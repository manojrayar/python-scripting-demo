import requests

url = "https://api.github.com/repos/octocat/Hello-World"

response = requests.get(url)

print("Status Code:", response.status_code)
print("Repo Name:", response.json()["name"])
