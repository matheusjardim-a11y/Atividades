frutas = ['morango','laranja','abacaxi','acerola','maracuja']

print("para remover digite um numero entre 0 e 4")
num = int(input("Qual fruta você deseja retirar?:"))

if num == 0:
    frutas.remove('morango')
    print(frutas)

elif num == 1:
    frutas.remove('laranja')
    print(frutas)

elif num == 2:
    frutas.remove('abacaxi')
    print(frutas)

elif num == 3:
    frutas.remove('acerola')
    print(frutas)

elif num == 4:
    frutas.remove('maracuja')
    print(frutas)