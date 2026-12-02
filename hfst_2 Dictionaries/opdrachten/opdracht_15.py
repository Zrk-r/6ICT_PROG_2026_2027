# Maak met behulp van onderstaande lijsten een dictionary van lijsten.

films = [ "The Holy Grail",
          "Life of Brian",
          "Meaning of Life",
          "Completely Different"]

scores = [
    [ 9, 10, 9.5, 8.5, 3, 7.5 ,8 ], # Grail
    [ 10, 10, 0, 9, 1, 8, 7.5, 8 ], # Brian
    [ 7, 6, 5 ],                    # Life
    [ 6, 5, 6, 6 ]                  # Different
] 

filmscores = {

}

print('Overzicht met gemiddelde scores per film...')
for index, film in enumerate(films):
    filmscores[film] = scores[index]

    gemiddeld = sum(scores[index]) / len(scores[index])
    gemiddeld = round(gemiddeld, 1)
    print(f'   - {film}: {gemiddeld}')

print(filmscores)