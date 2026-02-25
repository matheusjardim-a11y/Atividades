nota = []

for i in range(4):
    notas = float(input('Quais as notas?:'))
    nota.append(notas)
    total = len(nota)
    soma = sum(nota)
    media = soma/total

print(nota)
print('A média foi',media)
