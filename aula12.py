def massa():
    print('função para calcular IMC')
    nome = input('Digite seu nome: ')
    altura = float(input('Digite sua altura: '))
    peso = float(input('Digite seu peso: '))
    imc = peso / (altura * altura)

    print(f'IMC de {nome} é igual {imc:.2f}')

massa()