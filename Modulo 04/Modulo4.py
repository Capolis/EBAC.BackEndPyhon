def adicionar_produto(estoque):
    nome = input("Nome do produto: ").strip()
    
    if nome in estoque:
        print("Erro: Este produto já está cadastrado. Use a opção de atualizar quantidade.")
        return

    try:
        quantidade = int(input("Quantidade: "))
        preco = float(input("Preço: R$ "))
        
        # Criando o dicionário aninhado
        estoque[nome] = {"quantidade": quantidade, "preço": preco}
        print(f"Produto '{nome}' adicionado com sucesso!")
    except ValueError:
        print("Erro: Por favor, insira números válidos para quantidade e preço.")

def listar_produtos(estoque):
    if not estoque:
        print("O estoque está vazio.")
        return
        
    print("\n--- Lista de Produtos ---")
    # Ordenando alfabeticamente pela chave (nome do produto) usando lambda
    produtos_ordenados = sorted(estoque.items(), key=lambda item: item[0])
    
    for nome, dados in produtos_ordenados:
        qtd = dados['quantidade']
        preco = dados['preço']
        print(f"{nome}: {qtd} disponível(is) - R$ {preco:.2f}")
    print("-------------------------")

def remover_produto(estoque):
    nome = input("Nome do produto a ser removido: ").strip()
    
    if nome in estoque:
        del estoque[nome]
        print(f"Produto '{nome}' removido com sucesso!")
    else:
        print("Erro: Produto não encontrado.")

def atualizar_quantidade(estoque):
    nome = input("Nome do produto para atualizar: ").strip()
    
    if nome in estoque:
        try:
            nova_qtd = int(input("Nova quantidade: "))
            estoque[nome]["quantidade"] = nova_qtd
            print(f"Quantidade do produto '{nome}' atualizada para {nova_qtd}!")
        except ValueError:
            print("Erro: A quantidade deve ser um número inteiro.")
    else:
        print("Erro: Produto não encontrado.")

def exibir_menu():
    print("\n=== Menu do Estoque ===")
    print("1 - Adicionar produto")
    print("2 - Listar produtos")
    print("3 - Remover produto")
    print("4 - Atualizar quantidade de produto")
    print("5 - Sair")

def main():
    # Dicionário principal que armazenará todos os produtos
    estoque = {}
    
    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        
        if opcao == "1":
            adicionar_produto(estoque)
        elif opcao == "2":
            listar_produtos(estoque)
        elif opcao == "3":
            remover_produto(estoque)
        elif opcao == "4":
            atualizar_quantidade(estoque)
        elif opcao == "5":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida. Tente novamente.")

# Executa o programa
if __name__ == "__main__":
    main()