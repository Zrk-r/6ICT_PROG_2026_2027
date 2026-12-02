lijst_2D = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]




# 1ste for: overloopt alle sub-lijsten.
# for index_hoofd, sublijst in enumerate(lijst_2D):
#     if index_hoofd == 0 or index_hoofd == 2:
#         print(f"Rij {index_hoofd}: {sublijst}")
    
#     # 2de for: overloopt de elementen van iedere sub-lijst.
#     for index_sub, waarde in enumerate(sublijst):
#         if index_hoofd == 0 or index_hoofd == 2:
#             print(f"Rij {index_hoofd}, Kolom {index_sub}: {waarde}")

# Niveau 2
#     Tip! vergelijk de waarde van de hoofdindex (rij) met deze van subindex (kolom).

for index_hoofd, sublijst in enumerate(lijst_2D):
    if index_hoofd == index_hoofd:
        print(f"Rij {index_hoofd}: {sublijst}")
    
    # 2de for: overloopt de elementen van iedere sub-lijst.
    for index_sub, waarde in enumerate(sublijst):
        if index_hoofd == index_sub:
            print(f"Rij {index_hoofd}, Kolom {index_sub}: {waarde}")