# Start de oefen mee met onderstaande dictionary.
fruitmand = { # Sleutel is fruit, waarde is aantal
    "appel": 5,
    "banaan": 3,
    "kers": 50

}
# Print de dictionary-waarde gekoppeld aan onderstaande variabele
# fruit = "banaan"
# print( fruitmand[fruit] )

print(fruitmand)
fruitmand["mango"] = 1 # Nieuw element toegevoegd
print(fruitmand)


print(fruitmand)
fruitmand["banaan"] = 8 # Nieuw element toegevoegd
print(fruitmand)


print(fruitmand)
fruitmand["kers"] = fruitmand["kers"] - 43 
print(fruitmand)

print(fruitmand)
fruitmand.pop("kers") # element verwijderd
print(fruitmand)
