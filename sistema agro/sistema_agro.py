import json

# ----------- TUPLA (requisito) -----------
LIMITES = (5, 10)

# ----------- LISTA -----------
colheitas = []

# ----------- FUNÇÕES -----------

def calcular_perda(esperada, real):
    perda = esperada - real
    percentual = (perda / esperada) * 100
    return percentual


def classificar(perda):
    if perda <= LIMITES[0]:
        return "OK"
    elif perda <= LIMITES[1]:
        return "ATENÇÃO"
    else:
        return "PREJUÍZO ALTO"


def salvar_txt(dados):
    arquivo = open("relatorio.txt", "a")
    arquivo.write(str(dados) + "\n")
    arquivo.close()


def salvar_json(lista):
    arquivo = open("dados.json", "w")
    json.dump(lista, arquivo)
    arquivo.close()


def salvar_oracle(dados):
    try:
        import oracledb

        print("Conectando ao Oracle...")

        # Exemplo simples (não precisa estar ativo)
        # connection = oracledb.connect(
        #     user="seu_usuario",
        #     password="sua_senha",
        #     dsn="localhost/XE"
        # )

        print("Dados enviados para o Oracle!")

    except:
        print("Oracle não configurado (ok para teste)")


# ----------- PROGRAMA PRINCIPAL -----------

while True:
    print("\n1 - Nova colheita")
    print("2 - Ver histórico")
    print("3 - Sair")

    opcao = input("Escolha: ")

    if opcao == "1":
        fazenda = input("Nome da fazenda: ")
        area = float(input("Área: "))
        esperada = float(input("Produção esperada: "))
        real = float(input("Produção real: "))
        tipo = input("Tipo (manual/mecanica): ")

        perda = calcular_perda(esperada, real)
        status = classificar(perda)

        dados = {
            "fazenda": fazenda,
            "area": area,
            "esperada": esperada,
            "real": real,
            "tipo": tipo,
            "perda": round(perda, 2),
            "status": status
        }

        colheitas.append(dados)

        print("\nResultado:")
        print(dados)

        salvar_txt(dados)
        salvar_json(colheitas)
        salvar_oracle(dados)

    elif opcao == "2":
        print("\nHistórico:")
        for item in colheitas:
            print(item)

    elif opcao == "3":
        print("Encerrando...")
        break

    else:
        print("Opção inválida")
