""" Oefening 2 (  / 6)
Het kassasysteem van een bistro houdt de openstaande rekeningen per tafel bij.
In deze oefening ga je bestellingen toevoegen of tafels laten afrekenen.

Herhaal het volgende tot de gebruiker 'STOP' ingeeft bij de tafelnaam:
    - Vraag naar de tafelnaam (bv. 'Tafel 1').
    - Vraag welke actie de kelner wil uitvoeren: 'bestellen' of 'afrekenen'.

bestellen:
    - Vraag naar het bedrag van de nieuwe bestelling.
    - Als de tafel AL bestaat: tel het bedrag op bij de huidige rekening.
    - Als de tafel NOG NIET bestaat: voeg de tafel toe met dit bedrag.
    - Print de nieuwe totale rekening voor deze tafel.

afrekenen:        
    - Als de tafel AL bestaat: verwijder de tafel uit de dictionary met .pop()
      en print het totaal afgerekende bedrag.
    - Als de tafel NOG NIET bestaat: print een foutmelding dat er geen 
      openstaande rekening is voor deze tafel.

Print na het stoppen van de loop een overzicht van alle nog openstaande tafels.
"""

tafels = {
    'Tafel 1': 45.50,
    'Tafel 3': 22.00,
    'Tafel 4': 87.10
}


while True:

    for x, y in tafels.items():
        tafel_naam = input("Voer tafelnaam in: ")
        if tafel_naam ==  "STOP":
            break
        bestel_afreken = input("Welke actie ('bestellen' of 'afrekenen')? ")



        if tafel_naam in tafels:
            if x == 0:
                print(f"Fout: {tafel_naam} heeft geen openstaande rekening!")

            elif bestel_afreken == "bestellen":
                bedrag = int(input("Voer het bedrag in: "))
                nieuwe_totaal = tafels[tafel_naam] = y + bedrag
                print(f"Nieuw totaal voor {tafel_naam}: €{nieuwe_totaal}")

            elif bestel_afreken == "afrekenen":
                print(f"{x} heeft €{y} afgerekend en is nu vrij.")
                tafels[x] = y-y
    



""" 
VOORBEELD:
-------------------------------------------------------------------------------
Voer tafelnaam in: Tafel 1
Welke actie ('bestellen' of 'afrekenen')? bestellen
Voer het bedrag in: 12.50
Nieuw totaal voor Tafel 1: €58.0

Voer tafelnaam in: Tafel 3
Welke actie ('bestellen' of 'afrekenen')? afrekenen
Tafel 3 heeft €22.0 afgerekend en is nu vrij.

Voer tafelnaam in: Tafel 2
Welke actie ('bestellen' of 'afrekenen')? afrekenen
Fout: Tafel 2 heeft geen openstaande rekening!

Voer tafelnaam in: STOP

Nog openstaande rekeningen:
{'Tafel 1': 58.0, 'Tafel 4': 87.1}
-------------------------------------------------------------------------------
"""

