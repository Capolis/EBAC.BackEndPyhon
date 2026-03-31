# Classe base
class Animal:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def emitir_som(self):
        print("O animal emitiu um som genérico.")

# Classe filho
class Cachorro(Animal):
    def emitir_som(self):
        print("O cachorro latiu!")

# Classe filho
class Gato(Animal):
    def emitir_som(self):
        print("O gato miou!")

# --- Programa Principal ---
if __name__ == "__main__":
    # 1. Criando os objetos e definindo nomes e idades
    cachorro = Cachorro("Spyke", 7)
    gato = Gato("Frajola", 2)

    # 2. Exibindo informações e chamando os métodos
    print(f"Nome do cachorro: {cachorro.nome} | Idade: {cachorro.idade} anos")
    cachorro.emitir_som()
    
    print("-" * 30)
    
    print(f"Nome do gato: {gato.nome} | Idade: {gato.idade} anos")
    gato.emitir_som()