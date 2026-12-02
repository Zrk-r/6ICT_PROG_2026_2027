# Start de oefen mee met onderstaande dictionary.


# Print de zin "Planning van morgen."

# Overloop nu de verschillende delen van de dag. Ieder deel moet apart geprint worden. 
# De te printen regel is " - *onderdeel*: *tijd* u.

# Print eronder hoeveel uur er nog van de dag beschikbaar is "Je hebt X u over."
# Wijzig de tijden in de dictionary, zorg ervoor dat het aantal uren over correct is.
# 	Tip! Maak een teller aan boven de for-loop. 
#         Deze kan je gebruiken om de som van alle uren te bepalen. 
# Tip! Kan je ook .values() gebruiken?

planner = {
    "Slaap": 8,
    "Werk":  6,
    "Ontspanning": 10
}

print("Planning van morgen.")
for dagelijks, tijd in planner.items():
    print(f"  - {dagelijks}: {tijd} u.")
Teller = tijd - tijd

    
# 	In de opdrachtprompt ziet dit er als volgt uit.
# 	Voorbeeld 1	Voorbeeld 2 	Voorbeeld 3 
# 	Planning van morgen.	Planning van morgen.	Planning van morgen.
# 	 - Slaap: 8 u.	 - Slaap: 7 u.	 - Slaap: 8 u.
# 	 - Werk: 8 u.	 - Werk: 8 u.	 - Werk: 8 u.
# 	 - Ontspanning: 8 u.	 - Ontspanning: 8 u.	 - Ontspanning: 10 u.
# 	Je hebt 0 u over.	Je hebt 1 u over.	Je hebt -2 u over.
