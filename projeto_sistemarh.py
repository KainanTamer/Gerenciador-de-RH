import json
import re

ARQUIVO = "funcionarios.json"


class SistemaRH:
    def __init__(self):
        self.funcionarios = []
        self.carregar()

    def carregar(self):
        try:
            with open(ARQUIVO, "r", encoding="utf-8") as f:
                self.funcionarios = json.load(f)
        except FileNotFoundError:
            self.funcionarios = []

    def salvar(self):
        with open(ARQUIVO, "w", encoding="utf-8") as f:
            json.dump(self.funcionarios, f, indent=2, ensure_ascii=False)

    def nome_valido(self, nome):
        if len(nome.strip()) < 3:
            return False
        if not re.match(r"^[A-Za-zÀ-ÿ\s]+$", nome):
            return False
        return True

    def proximo_id(self):
        if not self.funcionarios:
            return 1
        return max(f["id"] for f in self.funcionarios) + 1

    def adicionar(self):
        print("\nAdicionar funcionário")

        while True:
            nome = input("Nome: ").strip()
            if self.nome_valido(nome):
                break
            print("Nome inválido.")

        cargo = input("Cargo: ").strip()
        if cargo == "":
            cargo = "Funcionário"

        while True:
            try:
                salario = float(input("Salário: "))
                if salario > 0:
                    break
                print("Salário inválido.")
            except ValueError:
                print("Digite um número.")

        funcionario = {
            "id": self.proximo_id(),
            "nome": nome,
            "cargo": cargo,
            "salario": salario,
            "ativo": True
        }

        self.funcionarios.append(funcionario)
        self.salvar()

        print("Funcionário cadastrado com sucesso.")

    def listar(self):
        ativos = [f for f in self.funcionarios if f["ativo"]]

        if not ativos:
            print("Nenhum funcionário ativo.")
            return

        print("\nFuncionários:")
        for f in ativos:
            print(f'{f["id"]} - {f["nome"]} ({f["cargo"]}) - R$ {f["salario"]:.2f}')

    def remover(self):
        self.listar()
        if not self.funcionarios:
            return

        try:
            id_func = int(input("\nID para remover: "))
        except ValueError:
            print("ID inválido.")
            return

        for f in self.funcionarios:
            if f["id"] == id_func and f["ativo"]:
                confirmar = input(f"Remover {f['nome']}? (s/n): ").lower()
                if confirmar == "s":
                    f["ativo"] = False
                    self.salvar()
                    print("Funcionário removido.")
                return

        print("Funcionário não encontrado.")


def main():
    sistema = SistemaRH()

    while True:
        print("\n1 - Adicionar")
        print("2 - Remover")
        print("3 - Listar")
        print("4 - Sair")

        opcao = input("Escolha: ")

        if opcao == "1":
            sistema.adicionar()
        elif opcao == "2":
            sistema.remover()
        elif opcao == "3":
            sistema.listar()
        elif opcao == "4":
            break
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
