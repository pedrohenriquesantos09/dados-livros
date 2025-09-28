# Passo 1: Classe Livro
# ---------------------------
class Livro:
    def __init__(self, titulo, autor, genero, quantidade):
        self.titulo = titulo
        self.autor = autor
        self.genero = genero
        self.quantidade = quantidade

    def __str__(self):
        return f"Título: {self.titulo} | Autor: {self.autor} | Gênero: {self.genero} | Quantidade: {self.quantidade}"


# ---------------------------
# Passo 2: Lista de livros
# ---------------------------
biblioteca = []


# ---------------------------
# Passo 3: Funções de gerenciamento
# ---------------------------
def cadastrar_livro():
    print("\n--- Cadastro de Novo Livro ---")
    titulo = input("Título: ")
    autor = input("Autor: ")
    genero = input("Gênero: ")
    while True:
        try:
            quantidade = int(input("Quantidade disponível: "))
            if quantidade < 0:
                print("A quantidade deve ser um número positivo.")
            else:
                break
        except ValueError:
            print("Digite um número válido para a quantidade.")
    livro = Livro(titulo, autor, genero, quantidade)
    biblioteca.append(livro)
    print(f"Livro '{titulo}' cadastrado com sucesso!\n")


def listar_livros():
    print("\n--- Lista de Livros ---")
    if not biblioteca:
        print("Nenhum livro cadastrado.")
    else:
        for i, livro in enumerate(biblioteca, start=1):
            print(f"{i}. {livro}")


def buscar_livro():
    print("\n--- Buscar Livro ---")
    titulo_busca = input("Digite o título do livro para buscar: ").lower()
    encontrados = [livro for livro in biblioteca if livro.titulo.lower() == titulo_busca]
    if encontrados:
        print("\nLivro(s) encontrado(s):")
        for livro in encontrados:
            print(livro)
    else:
        print("Nenhum livro encontrado com esse título.")


# ---------------------------
# Passo 4: Gráfico com Matplotlib
# ---------------------------
def gerar_grafico_genero():
    import matplotlib.pyplot as plt
    if not biblioteca:
        print("Nenhum livro para gerar gráfico.")
        return

    # Contar quantidade total de livros por gênero
    contagem_genero = {}
    for livro in biblioteca:
        contagem_genero[livro.genero] = contagem_genero.get(livro.genero, 0) + livro.quantidade

    # Dados para o gráfico
    generos = list(contagem_genero.keys())
    quantidades = list(contagem_genero.values())

    # Geração do gráfico
    plt.figure(figsize=(8, 5))
    plt.bar(generos, quantidades)
    plt.title("Quantidade de Livros por Gênero")
    plt.xlabel("Gênero")
    plt.ylabel("Quantidade de Livros")
    plt.tight_layout()
    plt.show()


# ---------------------------
# Programa principal
# ---------------------------
def main():
    while True:
        print("\n===== Sistema de Gerenciamento de Livros =====")
        print("1 - Cadastrar novo livro")
        print("2 - Listar todos os livros")
        print("3 - Buscar livro pelo título")
        print("4 - Gerar gráfico de quantidade por gênero")
        print("5 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_livro()
        elif opcao == "2":
            listar_livros()
        elif opcao == "3":
            buscar_livro()
        elif opcao == "4":
            gerar_grafico_genero()
        elif opcao == "5":
            print("Saindo do sistema. Até mais!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    main()