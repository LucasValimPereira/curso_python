primeiro = input('Digite um valor: ')
segundo = input('digite outro valor: ')

if primeiro > segundo:
    print(f'O primeiro {primeiro} valor é maior que o segundo{segundo}.')
elif segundo > primeiro:
    print(f'O segundo valor {segundo} é maior que o primeiro valor {primeiro}')
elif primeiro == segundo:
    print('Os dois são iguais')
else:
    print('Não tem valores')