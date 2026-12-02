lijst_2D = [ [4, 5, 1, 9, 3],
          [4, 6, 1],
          [8, 3, 5, 0],
          [7] ]


som = 0
for index_hoofd, sublijst in enumerate(lijst_2D):   
    for index_sub, i in enumerate(sublijst):
        som =  som + i

print(som)
