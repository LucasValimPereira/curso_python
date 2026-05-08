"""
Exercício
Peça ao usuário para digitar seu nome
Peça ao usuário para digitar sua idade
Se nome e idade forem digitados:
    Exiba:
        Seu nome é {nome}
        Seu nome invertido é {nome invertido}
        Seu nome contém (ou não) espaços
        Seu nome tem {n} letras
        A primeira letra do seu nome é {letra}
        A última letra do seu nome é {letra}
Se nada for digitado em nome ou idade: 
    exiba "Desculpe, você deixou campos vazios."
"""
nome = input('Insira seu nome: ')
idade = input('Insira sua idade: ')

if nome == "":
    print('Desculpe, você deixou campos vazios.')
else:
    print(f'Seu nome é {nome}')
    print(f'Seu nome é invertido é ,{nome[::-1]}')
    if ' ' == nome:
        print('Seu nome tem espaços.')
    else:
        print('Seu nome não tem espços.')
    print(f'Seu nome tem {len(nome)} letras')
    print(f'A primeira letra do seu nome é {nome[0:1:]}')
    print(f'A ultima letra do seu nome é {nome[:-2:-1]}')