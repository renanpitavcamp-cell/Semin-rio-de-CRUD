import json
import os

PASTA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO = os.path.join(PASTA, "reclamacoes.json")


def limpar_tela():
    os.system("cls" if os.name == "nt" else "clear")


def carregar():
    if not os.path.exists(ARQUIVO):
        return []
    try:
        with open(ARQUIVO, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        raise SystemExit("Arquivo JSON corrompido. Corrija-o antes de continuar.")


def salvar(dados):
    temporario = ARQUIVO + ".tmp"
    with open(temporario, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=4)
    os.replace(temporario, ARQUIVO)


def ler_texto(mensagem):
    while True:
        texto = input(mensagem).strip()
        if texto:
            return texto
        print("Até uma reclamação inútil precisa de texto.")


def buscar(dados):
    try:
        numero = int(input("ID da reclamação: "))
    except ValueError:
        print("Digite um número.")
        return None
    for item in dados:
        if item["id"] == numero:
            return item
    print("Reclamação não encontrada.")
    return None


def criar(dados):
    novo_id = max((item["id"] for item in dados), default=0) + 1
    nome = ler_texto("Seu nome: ")
    queixa = ler_texto("Sua reclamação: ")
    dados.append({"id": novo_id, "nome": nome, "queixa": queixa})
    salvar(dados)
    print(f"Protocolo {novo_id} registrado. Ninguém vai ler.")


def listar(dados):
    if not dados:
        print("Nenhuma reclamação. Milagre!")
    for item in dados:
        print(f'[{item["id"]}] {item["nome"]}: {item["queixa"]}')


def atualizar(dados):
    item = buscar(dados)
    if item:
        item["queixa"] = ler_texto("Nova reclamação: ")
        salvar(dados)
        print("Reclamação atualizada. Continua inútil.")


def excluir(dados):
    item = buscar(dados)
    if item and input("Excluir mesmo? (s/n): ").strip().lower() == "s":
        dados.remove(item)
        salvar(dados)
        print("Reclamação arquivada no esquecimento.")


def main():
    dados = carregar()
    acoes = {"1": criar, "2": listar, "3": atualizar, "4": excluir}
    while True:
        limpar_tela()
        print("=== DEPARTAMENTO DE RECLAMAÇÕES INÚTEIS ===")
        print("1-Criar  2-Listar  3-Atualizar  4-Excluir  0-Sair")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            break
        if opcao in acoes:
            acoes[opcao](dados)
        else:
            print("Opção inválida.")
        input("\nPressione Enter para continuar...")


if __name__ == "__main__":
    main()
