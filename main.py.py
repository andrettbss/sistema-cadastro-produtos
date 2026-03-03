import os

ARQUIVO = "produtos.txt"

def salvar_produto(nome, preco):
    with open(ARQUIVO, "a") as arquivo:
        arquivo.write(f"{nome},{preco}\n")

def listar_produtos():
    if not os.path.exists(ARQUIVO):
        print("Nenhum produto cadastrado.")
        return

    with open(ARQUIVO, "r") as arquivo:
        produtos = arquivo.readlines()
        if not produtos:
            print("Nenhum produto cadastrado.")
            return

        print("\n📦 Lista de Produtos:")
        for produto in produtos:
            nome, preco = produto.strip().split(",")
            print(f"- {nome} | R$ {preco}")

def buscar_produto(nome_busca):
    if not os.path.exists(ARQUIVO):
        print("Nenhum produto cadastrado.")
        return

    with open(ARQUIVO, "r") as arquivo:
        for produto in arquivo:
            nome, preco = produto.strip().split(",")
            if nome.lower() == nome_busca.lower():
                print(f"Produto encontrado: {nome} | R$ {preco}")
                return

    print("Produto não encontrado.")

def menu():
    while True:
        print("\n==== SISTEMA DE PRODUTOS ====")
        print("1 - Cadastrar produto")
        print("2 - Listar produtos")
        print("3 - Buscar produto")
        print("4 - Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            nome = input("Nome do produto: ")
            preco = input("Preço do produto: ")
            salvar_produto(nome, preco)
            print("Produto cadastrado com sucesso!")

        elif opcao == "2":
            listar_produtos()

        elif opcao == "3":
            nome = input("Digite o nome do produto: ")
            buscar_produto(nome)

        elif opcao == "4":
            print("Saindo...")
            break

        else:
            print("Opção inválida!")

menu()
