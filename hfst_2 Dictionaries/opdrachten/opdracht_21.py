lijst_2D = [
    [11, 12, 34, 14],
    [32, 22, 23, 24],
    [31, 32, 33, 12]
]

grootste = 0
rij = 0

for getallen in range(len(lijst_2D)):
    for getal in lijst_2D[getallen]:
        if getal > grootste:
            grootste = getal
            rij = getallen

print(grootste, rij)