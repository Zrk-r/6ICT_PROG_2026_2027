# nummers = ["+32 470 998301", "+32 483 313220", "+32 453 231456"]
# namen = ["Jan", "Piet", "Kapper Korneel"]

# naam_gebr = input("geef naam: ")

# for index, naam in enumerate(namen):
#     if naam_gebr == naam:
#         print(nummers[index])





# De dictionary boeken stelt de voorraad van een bibliotheek voor.

# Maak een programma dat het volgende doet:



# Als het boek al bestaat, pas dan het aantal exemplaren aan.
# Als het boek nog niet bestaat:
# Bij een positief getal: voeg het boek toe aan de dictionary.
# Bij een negatief getal: geef een foutmelding.
# Het aantal exemplaren mag nooit kleiner dan 0 worden.
# Geef in dat geval een foutmelding en verander niets.


# Welk boek? Harry Potter
# Hoeveel? -2
# Er zijn nu 3 exemplaren van Harry Potter.

# Welk boek? Batman
# Hoeveel? 4
# Er zijn nu 4 exemplaren van Batman.

# Welk boek? Minecraft
# Hoeveel? -20
# Fout! Er zijn slechts 7 exemplaren van Minecraft.

# Welk boek? STOP

# De bibliotheek heeft:
# - Harry Potter: 3
# - Lord of the Rings: 3
# - Minecraft: 7
# - Batman: 4

boeken = {
    "Harry Potter": 5,
    "Lord of the Rings": 3,
    "Minecraft": 7
}
while True:

    vraag_boek = input("Welke boek?: ")

    if vraag_boek == "STOP":
        break

    vraag_aantal = int(input("Hoeveel?: "))

    if vraag_boek in boeken:
        nieuwe_boeken = boeken[vraag_boek] + vraag_aantal

        if nieuwe_boeken < 0:
            print(f"Fout! Er zijn slechts {nieuwe_boeken} exemplaren van {vraag_boek}.")
        else: 
            boeken[vraag_boek] = nieuwe_boeken

            if vraag_aantal > 0:
                print(f"Er zijn nu {nieuwe_boeken} exemplaren van {vraag_boek}.")
            else: 
                print(f"Er zijn nu {nieuwe_boeken} exemplaren van {vraag_boek}.")
    else: 
        if vraag_aantal < 0:
            print("bestaat niet en kan niet verkocht worden")
        else:
            boeken[vraag_boek] = nieuwe_boeken
            print(f"Er zijn nu {nieuwe_boeken} {vraag_boek} in voorraad.")
    for vraag_boek, nieuwe_boeken in boeken.items():
        print(f"- {vraag_boek} = {nieuwe_boeken}")