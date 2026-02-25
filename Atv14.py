def num_int():
    try:
        num = int(input('Qual o número?: '))
        print('O número que vc digitou é inteiro.')

    except:
        print('Seu número não é inteiro')

num_int()