import os

lista = []

def inserir():
    os.system("cls")
    valor = input("Valor: ")
    lista.append(valor)

while True:
    print("Selecione uma opção")
    opcao = input("[i]nserir [a]pagar [l]istar: ")

    if opcao == "i":
        inserir()
    elif opcao == "a":
        indice_str = input(
            "Escolha o íncide para apagar: "
        )

        try:
            indice = int(indice_str)
            del lista[indice]
        except ValueError:
            print("Por faovr digite um número inteiro")
        except IndexError:
            print("Índice não existe na lista")
        except Exception:
            print("Erro desconhecido")
    elif opcao == "l":
        os.system("cls")

        if len(lista) == 0:
            print("Nada para listar")

        for i, valor in enumerate(lista):
            print(i, valor)
    else:
        print("Por favor, escolha i, a ou l.")
