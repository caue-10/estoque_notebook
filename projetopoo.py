class Notebook:
    def __init__(self, patrimonio, marca, modelo):
        self.patrimonio = patrimonio
        self.marca = marca
        self.modelo = modelo
        self.status = "Disponível"
        self.usuario = None

    def exibir_dados(self):
        print(f"Patrimônio: {self.patrimonio}")
        print(f"Marca: {self.marca}")
        print(f"Modelo: {self.modelo}")
        print(f"Status: {self.status}")

        if self.usuario:
            print(f"Em uso por: {self.usuario}")

        print("-" * 30)


class SistemaEstoque:
    def __init__(self):
        self.notebooks = []

    def cadastrar_notebook(self):
        patrimonio = input("Digite o patrimônio: ")
        marca = input("Digite a marca: ")
        modelo = input("Digite o modelo: ")

        notebook = Notebook(patrimonio, marca, modelo)
        self.notebooks.append(notebook)

        print("\nNotebook cadastrado com sucesso!\n")

    def listar_notebooks(self):
        if not self.notebooks:
            print("\nNenhum notebook cadastrado.\n")
            return

        print("\n===== LISTA DE NOTEBOOKS =====")

        for notebook in self.notebooks:
            notebook.exibir_dados()

    def retirar_notebook(self):
        patrimonio = input("Digite o patrimônio do notebook: ")

        for notebook in self.notebooks:
            if notebook.patrimonio == patrimonio:

                if notebook.status == "Em uso":
                    print("\nNotebook já está em uso.\n")
                    return

                usuario = input("Digite o nome do colaborador: ")

                notebook.status = "Em uso"
                notebook.usuario = usuario

                print("\nRetirada registrada com sucesso!\n")
                return

        print("\nNotebook não encontrado.\n")

    def devolver_notebook(self):
        patrimonio = input("Digite o patrimônio do notebook: ")

        for notebook in self.notebooks:
            if notebook.patrimonio == patrimonio:

                if notebook.status == "Disponível":
                    print("\nNotebook já está disponível.\n")
                    return

                notebook.status = "Disponível"
                notebook.usuario = None

                print("\nDevolução registrada com sucesso!\n")
                return

        print("\nNotebook não encontrado.\n")

    def menu(self):

        while True:

            print("===== SISTEMA DE ESTOQUE =====")
            print("1 - Cadastrar notebook")
            print("2 - Listar notebooks")
            print("3 - Retirar notebook")
            print("4 - Devolver notebook")
            print("5 - Sair")

            opcao = input("Escolha uma opção: ")

            if opcao == "1":
                self.cadastrar_notebook()

            elif opcao == "2":
                self.listar_notebooks()

            elif opcao == "3":
                self.retirar_notebook()

            elif opcao == "4":
                self.devolver_notebook()

            elif opcao == "5":
                print("\nSistema encerrado.")
                break

            else:
                print("\nOpção inválida.\n")


sistema = SistemaEstoque()
sistema.menu()
