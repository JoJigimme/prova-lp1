import os

ARQUIVO = "doacoes.txt"
menu = {1: "Cadastro doação", 2: "Lista doações", 3: "Consultar Estatística", 4: "Sair"}

list_idade = []
list_tipo = []

# 1. Carrega os dados já salvos no TXT quando o programa abre
if os.path.exists(ARQUIVO):
    with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            partes = linha.strip().split(";")
            if len(partes) == 2:
                list_idade.append(int(partes[0]))
                list_tipo.append(partes[1])


def cadastrar_doacao():
    while True:
        try:
            idade = int(input("Digite a idade do doador: "))
            if 16 <= idade <= 69:
                break
            else:
                print("Idade não qualifica para doação (16 a 69 anos).")
        except ValueError:
            print("Digite um número inteiro válido para a idade.")

    while True:
        tipo = input("Digite o tipo sanguíneo do doador (A, B, AB, O): ").upper().strip()
        if tipo in ["A", "B", "AB", "O"]:
            break
        else:
            print("Tipo sanguíneo inválido. Tente novamente.")

    list_idade.append(idade)
    list_tipo.append(tipo)

    # Salva no arquivo TXT no formato "idade;tipo" para facilitar a leitura depois
    with open(ARQUIVO, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{idade};{tipo}\n")

    print("Doação cadastrada e salva com sucesso!")


while True:
    titulo = "SISTEMA DE DOAÇÕES DO HEMOCENTRO"
    print("\n" + "=" * 40)
    print(f"{titulo:^40}")
    print("=" * 40)
    for i in range(1, 5):
        print(f"{i}. {menu[i]}")

    try:
        choice = int(input("Escolha uma opção: "))
        if choice not in menu:
            print("Opção inválida. Tente novamente.")
            continue
    except ValueError:
        print("Digite apenas o número da opção.")
        continue

    if choice == 1:
        cadastrar_doacao()

    elif choice == 2:
        if not list_idade:
            print("Nenhuma doação cadastrada.")
            desejo = input("Deseja cadastrar uma doação? (S/N): ").upper().strip()
            if desejo == "S":
                cadastrar_doacao()
        else:
            print("\n" + "=" * 40)
            print(f"{'DOAÇÕES CADASTRADAS':^40}")
            print("=" * 40)
            for idx, (idade, tipo) in enumerate(zip(list_idade, list_tipo), start=1):
                print(f"Doador {idx} - Idade: {idade} anos - Grupo Sanguíneo: {tipo}")

    elif choice == 3:
        if not list_idade:
            print("Nenhuma doação cadastrada.")
        else:
            quantidade_doacoes = len(list_idade)
            doadorvelho = max(list_idade)
            doadornovo = min(list_idade)
            tiposanguineo_doadorvelho = list_tipo[list_idade.index(doadorvelho)]
            tiposanguineo_doadornovo = list_tipo[list_idade.index(doadornovo)]

            print("\n" + "=" * 40)
            print(f"{'ESTATÍSTICAS':^40}")
            print("=" * 40)
            print(f"Quantidade total de doações: {quantidade_doacoes}")
            print("Tipos sanguíneos cadastrados:")
            print(f"  Tipo A: {list_tipo.count('A')} doadores")
            print(f"  Tipo B: {list_tipo.count('B')} doadores")
            print(f"  Tipo AB: {list_tipo.count('AB')} doadores")
            print(f"  Tipo O: {list_tipo.count('O')} doadores")
            print(f"Doador mais velho: {doadorvelho} anos (Tipo {tiposanguineo_doadorvelho})")
            print(f"Doador mais novo: {doadornovo} anos (Tipo {tiposanguineo_doadornovo})")

    elif choice == 4:
        print("Saindo do programa...")
        break
