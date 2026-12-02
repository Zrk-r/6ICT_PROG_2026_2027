vlucht_reservering_systeem = {
    'vluchten': {
        'VL001': {
            'van': 'New York',
            'naar': 'Los Angeles'
        },
        'VL002': {
            'van': 'Chicago',
            'naar': 'Miami'
        }
    },
    'passagiers': {
        'P001': {
            'naam': 'Alice Smith',
            'geboekte_vluchten': ['VL001']
        },
        'P002': {
            'naam': 'Bob Johnson',
            'geboekte_vluchten': ['VL002']
        }
    }
}

while True:
    print("\nDag beste gebruiker. Waarmee kan ik helpen?")
    print("1) Een vlucht boeken")
    print("2) Passagiers tonen")
    print("3) Een vlucht annuleren")
    print("4) Stoppen")

    keuze = input("Welke optie selecteren: ")

    if keuze == "1":
        naam = input("Geef je naam: ")

        for passagier in vlucht_reservering_systeem['passagiers'].values():
            if passagier['naam'] == naam:
                print("VL001: New York naar Los Angeles")
                print("VL002: Chicago naar Miami")

                vlucht = input("Welke vlucht wil je boeken? ")

                if vlucht in vlucht_reservering_systeem['vluchten']:
                    passagier['geboekte_vluchten'].append(vlucht)
                    print("Vlucht geboekt!")
                else:
                    print("Deze vlucht bestaat niet.")

    elif keuze == "2":
        vlucht = input("Geef het Vlucht-ID: ")

        for passagier in vlucht_reservering_systeem['passagiers'].values():
            if vlucht in passagier['geboekte_vluchten']:
                print(passagier['naam'])

    elif keuze == "3":
        naam = input("Geef je naam: ")

        for passagier in vlucht_reservering_systeem['passagiers'].values():
            if passagier['naam'] == naam:
                print(passagier['geboekte_vluchten'])
                vlucht = input("Welke vlucht wil je annuleren? ")

                if vlucht in passagier['geboekte_vluchten']:
                    passagier['geboekte_vluchten'].remove(vlucht)
                    print("Vlucht geannuleerd!")

    elif keuze == "4":
        print("Tot ziens!")
        break

    else:
        print("Ongeldige keuze.")