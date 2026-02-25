lista = []

def media_lista(lista):
    for i in range(4):
        num = float(input('Quais os números?:'))
        lista.append(num)
        total = len(lista)
        soma = sum(lista)
        media = soma/total

    print(lista)
    print('A média foi',media)

media_lista(lista)