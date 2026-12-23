lista=[]
while True:
        print()
        print ("   Minha lista de compras"""
        " ")
        print()
        print("Opção 1 para adicionar produto")
        print("Opção 2  ver a lista")
        print("Opção 3 para remover item")
        print("Opção 4 para sair")
        opcao=input("Escolha uma opção de 1 a 4: ")
        
        if opcao=="1":
                
                produto=str(input("Digite o nome do produto: "))
                lista.append(produto)
        elif opcao=="2":
                if len(lista)==0:
                       print("Lista vazia: Adicione um produto")
                else:
                       print(lista)
        elif opcao=="3":
            if len(lista)==0:
                        print("Lista vazia: Adicione um produto")
            else:
                   removido=str(input("Digite o nome do produto a ser removido:  "))
                   lista.remove(removido)
                   print("Produto removido")       
            
        elif opcao=="4":
              print("Lista encerrada!!!")
              break
        elif opcao!="1" and opcao!="2" and opcao!="3" and opcao!="4":
             print("Opção inválida. Escolha 1,2,3 ou 4.")