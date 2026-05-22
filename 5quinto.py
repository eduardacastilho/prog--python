import math


largura = 31.5
comprimento = 22.2
potencia_lampada = 10 

area = largura * comprimento

potencia_necessaria = 3 * area 

num_bocais = math.ceil(area/3)

qtd_lampadas = math.ceil(potencia_necessaria/potencia_lampada)
print(f'Potencia necessária: {potencia_necessaria}')
print(f'Quantidade de lampadas: {qtd_lampadas}')
print(f'Numero de bocais: {num_bocais}')


if qtd_lampadas > num_bocais:
    print('Precisamos de mais lampadas fortes')
else:
    print('Tudo iluminado')