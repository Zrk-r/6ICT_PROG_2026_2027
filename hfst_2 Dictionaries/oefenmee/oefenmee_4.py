# # Gebruik een zelfgemaakte dictionary (of onderstaande).
fruitmand = { # Sleutel is fruit, element is aantal
    "appel": 5,
    "banaan": 3,
    "kers": 50
}

# Oefen mee 4
# Maak een bestand oefenmee_4.py aan. Kies zelf of je commentaar schrijft bij de code.
# Gebruik de dictionary die je hebt opgesteld in oefen mee 1.

# Niveau 1
# Gebruik input() om de gebruiker naar een sleutel in jouw dictionary te vragen.
# Print vervolgens de waarde die overeenkomt met deze sleutel.

#         Voorbeeld in terminal (maakt gebruik van de dictionary fruitmand):
#         Welk soort fruit zoek je: banaan
#         Aantal banaan in mand: 3
#         input
# print
fruit_gevr = input("Welke soort fruit zoek je: ")
if fruit_gevr in fruitmand:
    print(f"Aantal {fruit_gevr} in mand: {fruitmand[fruit_gevr]} ")
    

# Niveau 2
# Een gebruiker kan opgeven wat deze wilt. Volgende situatie kan momenteel dus ook optreden.
#         Welk soort fruit zoek je: friet
#         KeyError: 'friet'
#         input
# foutmelding
        
# We willen dit niet. Er moet dus eerst gecontroleerd worden of de input van de gebruiker effectief in de dictionary zit. Voeg volgende functionaliteit toe aan de code.
#         • Sleutel bestaat: voer code uit Niveau 1 uit.
#         • Sleutel bestaat niet: print 'Kon *input* niet vinden in de fruitmand.'

#         Tip! Gebruik if ... In ... om te controleren of de input van de gebruiker in de dictionary bestaat.

# Een niet-bestaande sleutel als input heeft nu volgend resultaat.
#         Welk soort fruit zoek je: friet
#         Kon friet niet vinden in de fruitmand.
#         input
# print
        
fruit_gevr = input("Welke soort fruit zoek je: ")
if fruit_gevr in fruitmand:
    print(f"Aantal {fruit_gevr} in mand: {fruitmand[fruit_gevr]} ")
else:
    print(f"kon {fruit_gevr} niet vinden in de fruitmand")
    