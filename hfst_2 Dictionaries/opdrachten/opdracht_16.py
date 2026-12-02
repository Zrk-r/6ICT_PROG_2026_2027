# Print de lengte van de acteurs in onderstaande lijst van dictionaries.
info_acteurs = [
    {"name": "Q. Tarentino", "leeftijd": 59, "lengte": 170},
    {"name": "J. Travolta", "leeftijd": 68, "lengte": 178},
    {"name": "S.L. Jackson", "leeftijd": 73},
    {"name": "U. Thurman", "leeftijd": 53, "lengte": 158}
]


for index, info  in enumerate(info_acteurs):
    if "lengte" in info:
        print(f"de lengte van {info_acteurs[index]["name"]} is {info_acteurs[index]["lengte"]}")
    else:
         print(f"de lengte van {info_acteurs[index]["name"]} is niet gegeven")