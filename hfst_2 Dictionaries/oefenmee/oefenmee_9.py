# Start de oefen mee met onderstaande dictionary.


# Niveau 1
# Print de zin "Recept voor worst met wortelen en erwten."

# Overloop nu de verschillende ingrediënten van dit recept. Ieder ingrediënt moet apart geprint worden. De te printen regel is " - *ingrediënt*: *hoeveelheid* gr.
# De methode items() dient tijdens deze opdracht gebruikt te worden.

# recept = { # Sleutel is ingredi?nt, waarde is hoeveelheid
#     "Aardappelen": 800,
#     "Wortelen": 500,
#     "erwten": 300,
#     "Worsten": 400
# }

# for i in recept:
#     aantal_gram = recept[i]
#     print(f"- {i}: {aantal_gram} gram.")
# 	In de opdrachtprompt ziet dit er als volgt uit.
# 	Recept voor worst met wortelen en erwten.	print
# print
# print
# print
# print
# 	 - Aardappelen: 800 gr.
# 	 - Wortelen: 500 gr.
# 	 - erwten: 300 gr.
# 	 - Worsten: 400 gr.

# Niveau 2
# Dit recept is bedoeld voor groepen van 4. Vraag aan de gebruiker voor hoeveel hij dit gerecht wilt klaarmaken.
# Schaal de hoeveelheid eten naar dit aantal. Rond hoeveelheden altijd naar beneden af.

recept = { # Sleutel is ingredient, waarde is hoeveelheid
    "Aardappelen": 800,
    "Wortelen": 500,
    "erwten": 300,
    "Worsten": 400
}
aantal_man = int(input("Voor hoeveel man kook je: "))
for ingredient in recept:
    aantal_gram = recept[ingredient]
    print(f"- {ingredient}: {aantal_gram*aantal_man/4} gram.")
# 	In de opdrachtprompt ziet dit er als volgt uit.
# 	Voor hoeveel man kook je: 7	input
# print
# print
# print
# print
# print
# 	Recept voor gehakt met wortelen en erwten.
# 	 - Aardappelen: 1400 gr.
# 	 - Wortelen: 875 gr.
# 	 - erwten: 525 gr.
# 	 - Worsten: 700 gr.
