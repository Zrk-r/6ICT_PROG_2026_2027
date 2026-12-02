# Start de oefen mee met onderstaande dictionary.


# Vraag de gebruiker naar een stad. Print vervolgens de zin "Het is hier *temp* °C."
# Als de stad onbekend is, print dan in de plaats  "Het is hier ??? °C."
# Je moet de methode get() gebruiken tijdens deze oefening.

# 	In de opdrachtprompt ziet dit er als volgt uit.
# 	In welke stad bent u: Brussel	input
# print
# 	Het is hier 23 °C.
# 	In welke stad bent u: Oostende	input
# print
# 	Het is hier 21 °C.
# 	In welke stad bent u: Blahblah	Input
# print
# 	Het is hier ??? °C.

steden_temp = { # Sleutel is stad, waarde is temp 
    "Hasselt": 25,
    "Oostende": 21,
    "Antwerpen": 24,
    "Brussel": 23,
    "Luik": 23,
    "Namen": 24
}
for index, i in enumerate(steden_temp):
    stad_vraag = input("In welke stad bent u: ")

    if stad_vraag in steden_temp:
        temperatuur = steden_temp[stad_vraag]
        print(f"Het is hier {temperatuur} °C.")
    else:
        print("Het is hier ??? °C.")
        break
