# Dicionário para armazenar os alunos
cadastrados = {
    "nome": [],
    "idade": [],
    "peso": [],
    "altura": [],
    "imc": [],
    "status": []
}

# ---------------- VALIDAÇÃO ---------------- #

def validar_valores(pergunta, tipo):
    while True:
        try:
            valor = tipo(input(pergunta))
            if valor <= 0:
                print("Digite um valor maior que zero.")
                continue
            return valor
        except ValueError:
            print("Digite um valor válido.")

# ---------------- IMC ---------------- #

def calcular_imc_e_status(peso, altura):

    # Se a altura for maior que 3, considera que foi digitada em centímetros.
    if altura > 3:
        altura = altura / 100

    imc = round(peso / (altura ** 2), 2)

    if imc < 18.5:
        status = "abaixo do peso"
    elif imc < 25:
        status = "peso normal"
    elif imc < 30:
        status = "sobrepeso"
    else:
        status = "obeso"

    return imc, status

# ---------------- CADASTRO ---------------- #

def cadastro():
    while True:
        # Validação do nome
        while True:
            nome = input("Digite o nome do aluno(a): ").strip()
            if nome != "":
                break
            print("Digite um nome válido.")

        # Entrada dos demais dados usando a função de validação
        idade = validar_valores("Digite a idade: ", int)
        peso = validar_valores("Digite o peso (kg): ", float)
        altura = validar_valores("Digite a altura (m): ", float)

        # Calcula IMC e classificação
        imc, status = calcular_imc_e_status(peso, altura)

        # Armazenar dados
        cadastrados["nome"].append(nome)
        cadastrados["idade"].append(idade)
        cadastrados["peso"].append(peso)
        cadastrados["altura"].append(altura)
        cadastrados["imc"].append(imc)
        cadastrados["status"].append(status)

        continuar = input("Deseja adicionar mais um aluno (S/N)? ").strip().lower()
        if continuar != "s":
            break

# ---------------- LISTAR ---------------- #

def listar():
    if len(cadastrados["nome"]) == 0:
        print("\nNenhum aluno cadastrado.")
        return

    print("\n" + "=" * 15 + " LISTA DE ALUNOS " + "=" * 15)
    for i in range(len(cadastrados["nome"])):
      
            altura = cadastrados["altura"][i]

            if altura > 3:
                altura = altura / 100

            print(
                f"{i+1} - "
                f"{cadastrados['nome'][i]} | "
                f"{cadastrados['idade'][i]} anos | "
                f"{cadastrados['peso'][i]} kg | "
                f"{altura:.2f} m | "
                f"IMC: {cadastrados['imc'][i]:.2f} | "
                f"{cadastrados['status'][i].upper()}"
)
      
    print("=" * 48)

# ---------------- ESTATÍSTICAS ---------------- #

def estatisticas():
    if len(cadastrados["nome"]) == 0:
        print("\nNenhum aluno cadastrado.")
        return

    total_alunos = len(cadastrados["nome"])
    media_idade = sum(cadastrados["idade"]) / total_alunos
    
    velho = max(cadastrados["idade"])
    novo = min(cadastrados["idade"])
    indice_velho = cadastrados["idade"].index(velho)
    indice_novo = cadastrados["idade"].index(novo)

    # Contagem de status
    obeso = cadastrados["status"].count("obeso")
    sobrepeso = cadastrados["status"].count("sobrepeso")
    normal = cadastrados["status"].count("peso normal")
    abaixo = cadastrados["status"].count("abaixo do peso")

    print("\n========== ESTATÍSTICAS ==========")
    print(f"Total de alunos: {total_alunos}")
    print(f"Idade média: {media_idade:.1f} anos")
    print(f"Aluno mais velho: {cadastrados['nome'][indice_velho]} ({velho} anos)")
    print(f"Aluno mais novo: {cadastrados['nome'][indice_novo]} ({novo} anos)")
    print("\nClassificação IMC")
    print(f"Abaixo do peso : {abaixo}")
    print(f"Peso normal    : {normal}")
    print(f"Sobrepeso      : {sobrepeso}")
    print(f"Obeso          : {obeso}")

# ---------------- MENU ---------------- #

print("#" * 20, "BEM-VINDO À ACADEMIA NARA FIT", "#" * 20)

while True:
    print("\n1 - Cadastrar novo aluno")
    print("2 - Listar todos os alunos")
    print("3 - Ver estatísticas da academia")
    print("4 - Sair")

    try:
        opcao = int(input("Escolha uma opção: "))
    except ValueError:
        print("Digite apenas números.")
        continue

    if opcao == 1:
        cadastro()
        print("Cadastrado com sucesso!")
    elif opcao == 2:
        listar()
    elif opcao == 3:
        estatisticas()
    elif opcao == 4:
        if input("Deseja mesmo sair(s/n)?: ").lower() == "s":
            break
    else:
        print("Número inválido.")
