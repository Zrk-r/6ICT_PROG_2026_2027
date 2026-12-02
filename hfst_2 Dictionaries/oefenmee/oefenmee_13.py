# # Start de oefen mee met onderstaande dictionary.
# fruitmand = { # Sleutel is fruit, waarde is aantal
#     "appels": 2,
#     "bananen": 3,
#     "kersen": 10,
#     "mango's": 1
# }

# # Niveau 1
# # Overloop de verschillende soorten fruit van de dictionary. Vraag bij iedere soort hoeveel de gebruiker ervan wilt bijkopen. Update met dit aantal de waarde in de dictionary.
# # 	Tip! Vergeet niet de methode items() te gebruiken.


# for x, y in fruitmand.items():
#     vraag_bijkopen = int(input(f"Hoeveel {x} bijkopen (huidig aantal is {y}):  "))
#     fruitmand[x] = y + vraag_bijkopen

# for x, y in fruitmand.items():
#     print(f" - aantal {y} {x} ")

    






# 	In de opdrachtprompt ziet dit er als volgt uit.
# 	Hoeveel appels bijkopen (huidig aantal is 2): 3	input
# input
# input
# input
# 	Hoeveel bananen bijkopen (huidig aantal is 3): 1
# 	Hoeveel kersen bijkopen (huidig aantal is 10): 0
# 	Hoeveel mango's bijkopen (huidig aantal is 1): 2

# Print nu voor ieder fruitsoort het (nieuwe) aantal dat in de fruitmand zit.
# Ieder fruitsoort staat op een nieuwe regel.

# 	In de opdrachtprompt ziet dit er als volgt uit (dit is een vervolg op voorgaand voorbeeld).
# 	In de fruitmand zit momenteel.	print
# print
# print
# print
# print
# 	 - 5 appels
# 	 - 4 bananen
# 	 - 10 kersen
# 	 - 3 mango's










# Niveau 2
# Zorg ervoor dat de gebruiker fruit kan blijven bijkopen. 

# Zet een while True rond de code van Niveau 1. Vraag op het einde van de loop of de gebruiker meer fruit wilt bijkopen. Indien nee, onderbreek de while-loop. Print na de while-loop nog een laatste maal de inhoud van de dictionary. 

fruitmand = { # Sleutel is fruit, waarde is aantal
    "appels": 2,
    "bananen": 3,
    "kersen": 10,
    "mango's": 1
}



while True:
    for x, y in fruitmand.items():
        vraag_bijkopen = int(input(f"Hoeveel {x} bijkopen (huidig aantal is {y}):  "))
        fruitmand[x] = y + vraag_bijkopen

    for x, y in fruitmand.items():
        print(f" - aantal {y} {x} ")

    antwoord_vraag = input("Wilt u meer fruit bijkopen?: ")

    if antwoord_vraag == "nee":
        break
    
for x, y in fruitmand.items():
    print(f" - aantal {y} {x} ")