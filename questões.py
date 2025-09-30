# Questão 1

numero = int(input('Digite um número e eu direi se ele é par ou ímpar: '))
if numero %2 == 0:
    print(f'O número {numero} é par.')
else:
    print(f'O número {numero} é ímpar.')


# Questão 2

cont = 10
for i in range (10,-1, -1):
    print(cont)
    cont = cont - 1
    if cont == -1:
        print('Explosão!')


# Questão 3

medias = []
for i in range (1,5): 
    medias = float(input(f'Digite sua {i}° nota: '))



