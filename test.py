nummers = ["+32 470 998301", "+32 483 313220", "+32 453 231456"]
namen = ["Jan", "Piet", "Kapper Korneel"]

naam_gebr = input("geef naam: ")

for index, naam in enumerate(namen):
    if naam_gebr == naam:
        print(nummers[index])
    
