while True:
    #inserir as informações
    numero_1 = input('Digite um número: ')
    numero_2 = input('Digite outro número: ')
    operador = input('Digite o operador (+-/*): ')
    
    numeros_validos = None
    num_1_float = 0
    num_2_float = 0
    
    try:
        #verificar se são números e converte para float
        num_1_float = float(numero_1)
        num_2_float = float(numero_2)
        numeros_validos = True
    except:
        numeros_validos = None
    
    #caso algum dos input dos números esteja incorreto
    if numeros_validos is None:
        print('Um ou ambos números digitados são inválidos.')
        continue
    
    operadores_permitidos = '+-/*'
    
    #verifica se o operador selecionado não esta em operadores permitidos
    if operador not in operadores_permitidos:
        print('Operador inválido.')
        continue
    
    # verifica se tem mais de um operador
    if len(operador) > 1:
        print('Digite apenas um operador.')
        continue
    
    if operador == '+':
        print(f'{num_1_float} + {num_2_float}=', num_1_float + num_2_float)
    elif operador == '-':
        print(f'{num_1_float} - {num_2_float}=', num_1_float - num_2_float)
    elif operador == '/':
        print(f'{num_1_float} / {num_2_float}=', num_1_float / num_2_float)
    elif operador == '*':
        print(f'{num_1_float} * {num_2_float}=', num_1_float * num_2_float)
    else:
        print('Você não deveria estar aqui.')
    
    ###
    
    sair = input('Digite "S" para sair: ').lower().startswith("s")
    
    if sair == True:
        break