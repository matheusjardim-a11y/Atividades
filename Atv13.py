numeros = []

def par_impar():
    for i in range(6):
        num = int(input('Quais os números desejados?:'))
        numeros.append(num)
        if num % 2 == 0:
            print('Seu número é par.')
        else: 
            print('seu número é impar')

par_impar()