from cafe import Cafe
from sistema import Sistema 
from producao import Producao
from propriedade import Propriedade

def mostrar_menu():
    # A função é uma função  solta na tela e não pertence a nenhuma classe.
    # É uam  função que pode ser utilizadas para descrever a interface gráfica
    # dos elementos do nosso sistema
    print("=" * 40)
    print("       ☕ CAFÉTECH - IFSULDEMINAS")
    print("=" * 40)

    print("1 - Cadastrar café")
    print("2 - Cadastrar propriedade")
    print("3 - Registrar produção")
    print("4 - Listar cafés")
    print("5 - Listar propriedades")
    print("6 - Mostrar estatísticas")
    print("0 - Sair")


# ==========================================
# PROGRAMA PRINCIPAL
# ==========================================

sistema = Sistema()


while True:

    mostrar_menu()

    opcao = input("\nEscolha: ")

    if opcao == "0":

        print("Encerrando CaféTech...")
        break

    elif opcao == "1":

        nome = input("Nome do café: ")

        variedade = input("Variedade: ")

        safra = int(
            input("Safra: ")
        )

        preco = float(
            input("Preço da saca: ")
        )

        cafe = Cafe(
            nome,
            variedade,
            safra,
            preco
        )

        sistema.cadastrar_cafe(cafe)

        print(
            "Café cadastrado com sucesso!"
        )

    elif opcao == "2":

        nome = input(
            "Nome da propriedade: "
        )

        proprietario = input(
            "Proprietário: "
        )

        area = float(
            input("Área em hectares: ")
        )

        propriedade = Propriedade(
            nome,
            proprietario,
            area
        )

        sistema.cadastrar_propriedade(
            propriedade
        )

        print(
            "Propriedade cadastrada!"
        )

    elif opcao == "3":

        if not sistema.cafes:

            print(
                "Cadastre um café primeiro."
            )

            continue

        if not sistema.propriedades:

            print(
                "Cadastre uma propriedade primeiro."
            )

            continue

        print("\nCafés:")

        sistema.listar_cafes()

        indice_cafe = int(
            input("Escolha o café: ")
        )

        cafe = sistema.cafes[indice_cafe]

        sacas = float(
            input("Quantidade de sacas: ")
        )

        data = input(
            "Data da produção: "
        )

        producao = Producao(
            cafe,
            sacas,
            data
        )

        print("\nPropriedades:")

        sistema.listar_propriedades()

        indice_propriedade = int(
            input("Escolha a propriedade: ")
        )

        propriedade = sistema.propriedades[
            indice_propriedade
        ]

        propriedade.registrar_producao(
            producao
        )

        print(
            "Produção registrada com sucesso!"
        )

    elif opcao == "4":

        sistema.listar_cafes()

    elif opcao == "5":

        sistema.listar_propriedades()

    elif opcao == "6":

        sistema.mostrar_estatisticas()

    else:

        print("Opção inválida!")