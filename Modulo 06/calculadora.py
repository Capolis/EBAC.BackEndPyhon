def calculadora():
    # Definição das operações usando funções anônimas (lambda)
    operacoes = {
        '1': lambda x, y: x + y,
        '2': lambda x, y: x - y,
        '3': lambda x, y: x * y,
        '4': lambda x, y: x / y
    }
    
    nomes_operacoes = ["Soma", "Subtração", "Multiplicação", "Divisão"]

    while True:
        # 1. Solicitação e validação dos números com try-except
        while True:
            try:
                num1 = float(input("Insira o primeiro número: "))
                num2 = float(input("Insira o segundo número: "))
                break
            except ValueError:
                print("Valor inválido! Por favor, insira apenas números.\n")

        # 2 e 6. Criação do menu dinâmico com list comprehension
        print("Escolha uma operação:")
        menu = [f"{i+1} - {nome}" for i, nome in enumerate(nomes_operacoes)]
        for item in menu:
            print(item)

        # 3. Escolha e validação da operação
        while True:
            escolha = input("Opção: ").strip()
            if escolha in operacoes:
                print(f"Você escolheu: {nomes_operacoes[int(escolha)-1]}")
                break
            else:
                print("Operação inválida. Por favor, escolha um número de 1 a 4.\n")

        # 4. Tratamento específico para a divisão por zero
        if escolha == '4':
            while num2 == 0:
                try:
                    num2 = float(input("Divisão por zero não é permitida. Por favor, insira outro número: "))
                except ValueError:
                    print("Valor inválido! Por favor, insira apenas números.")

        # 5. Execução da operação escolhida usando a função lambda correspondente
        resultado = operacoes[escolha](num1, num2)
        print(f"O resultado é: {resultado}")

        # Condição de continuação ou encerramento
        continuar = input("Deseja realizar outra operação? (S/N): ").strip().upper()
        print("-" * 30)
        if continuar != 'S':
            print("Calculadora encerrada. Até logo!")
            break

# Executa o programa principal
if __name__ == "__main__":
    calculadora()