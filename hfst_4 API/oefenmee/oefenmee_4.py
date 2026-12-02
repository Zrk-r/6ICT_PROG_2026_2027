import requests, json

url = "https://api.adviceslip.com/advice/search/api"
response_json = requests.get(url).json()

with open(r"hfst_4 API\oefenmee\advice.json", "w") as file:
    json.dump(response_json, file)
    print("Data gedumpt!")

print("Hier is wat wijsheid over API's...")
print(response_json["slips"][0]["advice"])