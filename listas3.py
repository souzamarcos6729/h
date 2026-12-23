def menu_lista():
    print("\n=== MENU LISTA DE COMPRAS ===")
    print("1 - Adicionar item")  
    print("2 - Ver lista")
    print("3 - Remover item")
    print("0 - Sair")

def adicionar_produto(lista: list[str])->None:
    produto=input("Adicione o produto")
    lista.append(produto)
    print("O produto foi adicionado")
def Ver_lista(lista:list[str]) ->None:
    print(lista)
def main()->None:
    listas: list[str] = []
    while True:
        menu_lista()
        opcao=input("Escolha uma opcão: ")
        if opcao=="1":
            adicionar_produto(listas)
        elif opcao=="2":
            Ver_lista()
            break
        else:
            print("Opção inválida")

print(main)

