dambord_2D = [
    ['W', 'Z', 'W', 'Z', 'W', 'Z'],
    ['Z', 'W', 'Z', 'W', 'Z', 'W'],
    ['W', 'Z', 'W', 'Z', 'W', 'Z'],
    ['Z', 'W', 'Z', 'W', 'Z', 'W'],
    ['W', 'Z', 'W', 'Z', 'W', 'Z'],
    ['Z', 'W', 'Z', 'W', 'Z', 'W']
]

print(' ----INPUT----')
rij = int(input('geef een rij op: '))
kolom = int(input('geef een kolom op: '))
if rij > len(dambord_2D) or kolom > len(dambord_2D[0]):
    print('te groootttttt')
else:
    coordinatie = dambord_2D[rij][kolom]
    print(' ----RESULTAAT----')
    print(f'Op deze INDEX staat: {coordinatie}')
