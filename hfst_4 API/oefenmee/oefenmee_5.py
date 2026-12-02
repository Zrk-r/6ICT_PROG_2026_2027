import requests, json

url = "https://v2.jokeapi.dev/joke/Christmas?safe-mode&amount=3"

response_json = requests.get(url).json()
teller = 0


with open(r"hfst_4 API\oefenmee\oefening_5.json", "w") as fp:
    json.dump(response_json, fp)

for grap in response_json["jokes"]:
    teller = teller + 1
    print(f'grap {teller} ...')

    if "joke" in grap:
        print(grap["joke"])
        
    else:

        print(grap["setup"])
        print(grap["delivery"])


