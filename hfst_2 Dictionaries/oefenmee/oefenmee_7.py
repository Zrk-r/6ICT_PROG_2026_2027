# Start de oefen mee met onderstaande dictionary.


# Stel een while-loop op. Vraag via input() naar de naam van de gebruiker.
# 	• Staat de naam in de gastenlijst?
# Verwijder het overeenkomend element dan uit de dictionary (via pop).
# Print hierna de zin: "Welkom *job* *naam*. Kom binnen."
# 	• Staat de naam niet op de gastenlijst?
# Print dan "De naam *naam* staat niet op de lijst.
# De while-loop stopt als de gebruiker STOP ingeeft bij de input.

# 	In de opdrachtprompt ziet dit er als volgt uit.
# 	Wie bent u: Kurt	input
# print

# input
# print

# input
# print

# input
# print

# input
# 	De naam Kurt staat niet op de lijst.
# 	-------------
# 	Wie bent u: Jan
# 	Welkom reporter Jan. Kom binnen.
# 	-------------
# 	Wie bent u: Joris
# 	Welkom regisseur Joris. Kom binnen.
# 	-------------
# 	Wie bent u: Jan
# 	De naam Jan staat niet op de lijst.
# 	-------------
# 	Wie bent u: STOP

gasten = { # Sleutel is naam, waarde is job.
    "Jan":     "reporter",
    "Piet":    "acteur",
    "Joris":   "regisseur",
    "Korneel": "scenarist"
}


while True:
    vraag_naam = input("Wie bent u?: ")

    if vraag_naam == "STOP":
        break

    if vraag_naam in gasten:
        waarde = gasten[vraag_naam]
        print(f"Welkom {waarde} {vraag_naam}. Kom binnen.")
        gasten.pop(vraag_naam)
        
    else:
        print("Zit er niet in")
