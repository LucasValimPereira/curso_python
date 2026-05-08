"""
Introdução ao try/except
try -> tentar executar o código
except -> ocorreu algum erro ao tentar executar
"""
num = input('Digite um número: ')

try:
    num_float = float(num)
    print('STR: ', num)
    print('Float: ', num_float)
    print(f'O dobro de {num} é {num_float * 2:.2f}')
except:
    print('Isso não é um número')

# if numero_str.isdigit():
#     numero_float = float(numero_str)
#     print(f'O dobro de {numero_str} é {numero_float * 2:.2f}')
# else:
#     print('Isso não é um número')