# Gebruik onderstaande dictionary van dictionaries voor deze opdracht.
landinfo = {
    "belgie": {
        "provincie": {
            "naam": "limburg",
            "weetjes": {
                "oppervlakte":  2.422,
                "inwoners": 885.951,
                "gouverneur": "Jos Lantmeeters"
            }
        }
    }
}

print(list(landinfo["belgie"]['provincie']["weetjes"].keys())[2])

landinfo["belgie"]["provincie"]["informatie"] = landinfo["belgie"]["provincie"].pop("weetjes")

print(landinfo)
inwoners = [
    ["mannen", "49.77%"], # Sleutel = mannen,  waarde = 49.77%
    ["vrouwen", "50.23%"] # Sleutel = vrouwen, waarde = 50.23%
]

for geslacht, percentage in inwoners:
    landinfo["belgie"]["provincie"][geslacht] = percentage
print(landinfo)