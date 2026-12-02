# Maak voor deze oefen mee gebruik van onderstaande lijst van dictionaries.
film_reviews = [
    {'Matrix': 9.2, 'Avatar': 8.8, 'Fury': 9.0, 'Skyfall': 8.1},
    {'Matrix': 3.5, 'Avatar': 1, 'Fury': 8, 'Skyfall': 4},
    {'Matrix': 10, 'Avatar': 3, 'Fury': 7, 'Skyfall': 5}
]

for index, persoon in enumerate(film_reviews):
    print(f"Persoon {index+1} gaf:")
    
    for film, score in persoon.items():
        print(f"{film} een {score} op 10")

        scores = list(persoon.values())
        gemiddelde = sum(scores) / len(scores)
        gemiddelde = round(gemiddelde, 1)

    print(f"Persoon {index+1} heeft de films een gemiddelde score van {gemiddelde} op 10 gegeven.")
    print("----")