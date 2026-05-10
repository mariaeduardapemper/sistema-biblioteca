class Livro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True

class Usuario:
    def __init__(self, nome):
        self.nome = nome
        self.livros_emprestados = []

class Biblioteca:
    def __init__(self):
        self.livros = []

    def adicionar_livro(self, livro):
        self.livros.append(livro)
        print(f"Livro '{livro.titulo}' adicionado com sucesso!\n")

    def listar_livros_disponiveis(self):
        print("\n---Livros disponíveis")
        encontrado = False
        for livro in self.livros:
            if livro.disponivel:
                print(f"{livro.titulo} - {livro.autor}")
                encontrado = True
            if not encontrado:
                print("Nenhum livro disponível")

    def listar_todos_livros(self):
        print("\n ---Todos os livros---")
        if not self.livros:
            print("Nenhum livro cadastrado")
        for livro in self.livros:
            status = "Disponível" if livro.disponivel else "Emprestado"
            print(f"{livro.titulo} - {livro.autor} ({status})")


    def emprestar_livro(self, titulo, usuario):
        for livro in self.livros:
            if livro in self.livros:
                if livro.titulo.lower() == titulo.lower() and livro.disponivel:
                    livro.disponivel = False
                    usuario.livros_emprestados.append(livro)
                    print(f"{usuario.nome} pegou {livro.titulo}")

            return
        print("Livro não disponível")

    
    def devolver_livro(self, titulo, usuario):
        for livro in usuario.livros_emprestados:
            if livro.titulo.lower() == titulo.lower():
                livro.disponivel = True
                usuario.livros_emprestados.remove(livro)
                print(f"{usuario.nome} devolveu (livro.titulo)")

                return
            print("Livro não encontrado entre os emprestados")

biblioteca = Biblioteca()
usuario_logado = Usuario("Maria Eduarda")
def menu():
        
    print()
    print(" 1 - Adicionar Livro")
    print(" 2 - Remover livro")
    print(" 3 - Listar livros disponíveis")
    print(" 4 - Emprestar livro")
    print(" 5 - Devolver livro")
    print("0 - Sair")
    print()



opcao = 1

while opcao != 0:
    menu()
    opcao = int(input("Escolha uma opção: "))



    match opcao:
        case 1:
            titulo = input("Digite o título do livro: ")
            autor = input("Digite o autor: ")
            livro = Livro(titulo, autor)   # assumindo que você tenha a classe Livro
            biblioteca.adicionar_livro(livro)
        case 2:
            titulo = input("Digite o título do livro que quer remover: ")
            biblioteca.remover_livro(titulo)

        case 3:
            biblioteca.listar_livros_disponiveis()

        case 4:
            titulo = input("Digite o título do livro que deseja pegar: ")
            usuario = usuario_logado  # você precisa ter um usuário para pegar o livro
            biblioteca.emprestar_livro(titulo, usuario)

        case 5:    
            titulo = input("Digite o título do livro que deseja devolver: ")
            usuario = usuario_logado
            biblioteca.devolver_livro(titulo, usuario)
    
        case 0:
            print("Saindo do sistema")

        case _:
            print("Opção inválida, tente novamente")
