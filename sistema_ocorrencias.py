import random

ocorrencias = []
pilha_historico = []
fila_atendimento = []
heap_prioridade = []
arvore_raiz = None
tabela_hash = [[] for _ in range(20)]

contador_chegada = 0
proximo_id = 1000


# ---------- ARVORE BINARIA (busca por ID) ----------

class NoArvore:
    def __init__(self, ocorrencia):
        self.ocorrencia = ocorrencia
        self.esquerda = None
        self.direita = None


def inserir_arvore(raiz, ocorrencia):
    if raiz is None:
        return NoArvore(ocorrencia)

    if ocorrencia["id"] < raiz.ocorrencia["id"]:
        raiz.esquerda = inserir_arvore(raiz.esquerda, ocorrencia)
    elif ocorrencia["id"] > raiz.ocorrencia["id"]:
        raiz.direita = inserir_arvore(raiz.direita, ocorrencia)

    return raiz


def buscar_arvore(raiz, id_busca):
    if raiz is None:
        return None

    if id_busca == raiz.ocorrencia["id"]:
        return raiz.ocorrencia
    elif id_busca < raiz.ocorrencia["id"]:
        return buscar_arvore(raiz.esquerda, id_busca)
    else:
        return buscar_arvore(raiz.direita, id_busca)


# ---------- HEAP (prioridade) ----------

def heap_subir(heap, i):
    while i > 0:
        pai = (i - 1) // 2
        if heap[i]["prioridade"] > heap[pai]["prioridade"]:
            heap[i], heap[pai] = heap[pai], heap[i]
            i = pai
        else:
            break


def heap_descer(heap, i):
    tamanho = len(heap)
    while True:
        esq = 2 * i + 1
        dir = 2 * i + 2
        maior = i

        if esq < tamanho and heap[esq]["prioridade"] > heap[maior]["prioridade"]:
            maior = esq
        if dir < tamanho and heap[dir]["prioridade"] > heap[maior]["prioridade"]:
            maior = dir

        if maior == i:
            break

        heap[i], heap[maior] = heap[maior], heap[i]
        i = maior


def heap_inserir(heap, ocorrencia):
    heap.append(ocorrencia)
    heap_subir(heap, len(heap) - 1)


def heap_remover_maior(heap):
    if len(heap) == 0:
        return None

    maior = heap[0]
    ultimo = heap.pop()

    if len(heap) > 0:
        heap[0] = ultimo
        heap_descer(heap, 0)

    return maior


# ---------- HASH TABLE (busca por nome ou tipo) ----------

def hash_funcao(chave):
    soma = 0
    for letra in chave.lower():
        soma = soma + ord(letra)
    return soma % len(tabela_hash)


def hash_inserir(tabela, chave, ocorrencia):
    indice = hash_funcao(chave)
    for item in tabela[indice]:
        if item[0] == chave.lower():
            item[1].append(ocorrencia)
            return
    tabela[indice].append([chave.lower(), [ocorrencia]])


def hash_buscar(tabela, chave):
    indice = hash_funcao(chave)
    for item in tabela[indice]:
        if item[0] == chave.lower():
            return item[1]
    return []


# ---------- ORDENAÇÃO MANUAL (bubble sort) ----------

def bubble_sort(lista, criterio):
    vetor = lista.copy()
    n = len(vetor)

    for i in range(n - 1):
        for j in range(n - 1 - i):
            if criterio(vetor[j]) < criterio(vetor[j + 1]):
                vetor[j], vetor[j + 1] = vetor[j + 1], vetor[j]

    return vetor


# ---------- FUNCIONALIDADES DO MENU ----------

def cadastrar_ocorrencia():
    global arvore_raiz, contador_chegada, proximo_id

    print("\nCADASTRAR OCORRÊNCIA")

    nome = input("Nome do requisitante: ")
    proximo_id += 1
    id_ocorrencia = proximo_id

    tipo = input("Tipo da ocorrência: ")
    descricao = input("Descrição: ")
    prioridade = int(input("Prioridade de 1 a 5: "))

    contador_chegada += 1

    ocorrencia = {
        "id": id_ocorrencia,
        "nome": nome,
        "tipo": tipo,
        "descricao": descricao,
        "prioridade": prioridade,
        "status": "Aberto",
        "chegada": contador_chegada,
    }

    ocorrencias.append(ocorrencia)
    fila_atendimento.append(ocorrencia)
    arvore_raiz = inserir_arvore(arvore_raiz, ocorrencia)
    heap_inserir(heap_prioridade, ocorrencia)
    hash_inserir(tabela_hash, nome, ocorrencia)
    hash_inserir(tabela_hash, tipo, ocorrencia)
    pilha_historico.append("Cadastro da ocorrência " + str(id_ocorrencia))

    print("\nOcorrência cadastrada!")
    print("ID:", id_ocorrencia)


def listar_ocorrencias():
    print("\nLISTAR OCORRÊNCIAS")

    if len(ocorrencias) == 0:
        print("Nenhuma ocorrência cadastrada.")
        return

    for oc in ocorrencias:
        print(oc["id"], "-", oc["nome"], "-", oc["tipo"],
              "- Prioridade:", oc["prioridade"], "- Status:", oc["status"])


def atender_por_chegada():
    print("\nATENDER PELA FILA (ORDEM DE CHEGADA)")

    if len(fila_atendimento) == 0:
        print("Não há ocorrências na fila.")
        return

    oc = fila_atendimento.pop(0)
    oc["status"] = "Atendido"
    pilha_historico.append("Atendimento pela fila: " + str(oc["id"]))

    print("Atendendo ocorrência mais antiga:")
    print(oc["id"], "-", oc["nome"], "-", oc["tipo"])


def atender_por_prioridade():
    print("\nATENDER PELA PRIORIDADE (HEAP)")

    if len(heap_prioridade) == 0:
        print("Não há ocorrências pendentes.")
        return

    oc = heap_remover_maior(heap_prioridade)
    oc["status"] = "Atendido"
    pilha_historico.append("Atendimento por prioridade: " + str(oc["id"]))

    print("Atendendo ocorrência crítica:")
    print(oc["id"], "-", oc["nome"], "- Prioridade:", oc["prioridade"])


def buscar_por_id():
    print("\nBUSCAR OCORRÊNCIA POR ID")
    try:
        id_busca = int(input("Digite o ID (ex: 1001): "))
    except ValueError:
        print("ID inválido.")
        return

    resultado = buscar_arvore(arvore_raiz, id_busca)

    if resultado:
        print("Ocorrência encontrada:")
        print(resultado)
    else:
        print("Ocorrência não encontrada.")


def buscar_por_nome_ou_tipo():
    print("\nBUSCAR POR NOME OU TIPO")
    chave = input("Digite o nome ou tipo: ")

    resultados = hash_buscar(tabela_hash, chave)

    if len(resultados) == 0:
        print("Nenhuma ocorrência encontrada.")
        return

    for oc in resultados:
        print(oc["id"], "-", oc["nome"], "-", oc["descricao"])


def ordenar_ocorrencias():
    print("\nORDENAR OCORRÊNCIAS")
    print("1 - Por prioridade")
    print("2 - Por nome")
    opcao = input("Escolha: ")

    if opcao == "1":
        ordenado = bubble_sort(ocorrencias, lambda o: o["prioridade"])
    elif opcao == "2":
        ordenado = bubble_sort(ocorrencias, lambda o: o["nome"])
    else:
        print("Opção inválida.")
        return

    for oc in ordenado:
        print(oc["id"], "-", oc["nome"], "- Prioridade:", oc["prioridade"])


def ver_historico():
    print("\nHISTÓRICO DE AÇÕES")

    if len(pilha_historico) == 0:
        print("Nenhuma ação registrada.")
        return

    for i in range(len(pilha_historico) - 1, -1, -1):
        print(pilha_historico[i])


def desfazer_ultima_acao():
    print("\nDESFAZER ÚLTIMA AÇÃO")

    if len(pilha_historico) == 0:
        print("Não há ações para desfazer.")
        return

    ultima = pilha_historico.pop()
    print("Última ação removida:", ultima)


# ---------- DESAFIO EXTRA 1: salvar e carregar em .txt ----------

def salvar_em_txt():
    print("\nSALVAR EM ARQUIVO")
    nome_arquivo = input("Nome do arquivo (ex: dados.txt): ")

    arquivo = open(nome_arquivo, "w", encoding="utf-8")
    for oc in ocorrencias:
        linha = (str(oc["id"]) + ";" + oc["nome"] + ";" + oc["tipo"] + ";" +
                  oc["descricao"] + ";" + str(oc["prioridade"]) + ";" +
                  oc["status"] + ";" + str(oc["chegada"]) + "\n")
        arquivo.write(linha)
    arquivo.close()

    print("Dados salvos em", nome_arquivo)


def carregar_de_txt():
    global arvore_raiz, contador_chegada, proximo_id

    print("\nCARREGAR ARQUIVO")
    nome_arquivo = input("Nome do arquivo (ex: dados.txt): ")

    try:
        arquivo = open(nome_arquivo, "r", encoding="utf-8")
    except FileNotFoundError:
        print("Arquivo não encontrado.")
        return

    linhas = arquivo.readlines()
    arquivo.close()

    for linha in linhas:
        partes = linha.strip().split(";")
        if len(partes) != 7:
            continue

        oc = {
            "id": int(partes[0]),
            "nome": partes[1],
            "tipo": partes[2],
            "descricao": partes[3],
            "prioridade": int(partes[4]),
            "status": partes[5],
            "chegada": int(partes[6]),
        }

        ocorrencias.append(oc)
        fila_atendimento.append(oc)
        arvore_raiz = inserir_arvore(arvore_raiz, oc)
        heap_inserir(heap_prioridade, oc)
        hash_inserir(tabela_hash, oc["nome"], oc)
        hash_inserir(tabela_hash, oc["tipo"], oc)

        if oc["chegada"] > contador_chegada:
            contador_chegada = oc["chegada"]
        if oc["id"] > proximo_id:
            proximo_id = oc["id"]

    print("Dados carregados de", nome_arquivo)


# ---------- DESAFIO EXTRA 2: gerar massa de testes ----------

def gerar_massa_de_testes():
    global arvore_raiz, contador_chegada, proximo_id

    print("\nGERAR MASSA DE TESTES")
    quantidade = int(input("Quantas ocorrências deseja gerar? "))

    nomes = ["Ana", "Bruno", "Carla", "Diego", "Elisa", "Felipe", "Gabriela"]
    tipos = ["Laboratorio", "Documento", "Suporte", "Reserva", "Emprestimo"]

    for i in range(quantidade):
        nome = random.choice(nomes)
        tipo = random.choice(tipos)
        descricao = "Ocorrencia gerada automaticamente para teste"
        prioridade = random.randint(1, 5)
        proximo_id += 1
        id_ocorrencia = proximo_id

        contador_chegada += 1

        oc = {
            "id": id_ocorrencia,
            "nome": nome,
            "tipo": tipo,
            "descricao": descricao,
            "prioridade": prioridade,
            "status": "Aberto",
            "chegada": contador_chegada,
        }

        ocorrencias.append(oc)
        fila_atendimento.append(oc)
        arvore_raiz = inserir_arvore(arvore_raiz, oc)
        heap_inserir(heap_prioridade, oc)
        hash_inserir(tabela_hash, nome, oc)
        hash_inserir(tabela_hash, tipo, oc)

    pilha_historico.append("Geracao de massa de testes (" + str(quantidade) + " ocorrencias)")
    print(quantidade, "ocorrências geradas com sucesso.")


# ---------- MENU PRINCIPAL ----------

while True:
    print("\n===== SISTEMA DE OCORRÊNCIAS ACADÊMICAS =====")
    print("1 - Cadastrar ocorrência")
    print("2 - Listar todas as ocorrências")
    print("3 - Atender próxima ocorrência pela fila")
    print("4 - Atender ocorrência de maior prioridade")
    print("5 - Buscar ocorrência por ID")
    print("6 - Buscar ocorrências por nome ou tipo")
    print("7 - Ordenar ocorrências")
    print("8 - Ver histórico de ações")
    print("9 - Desfazer última ação")
    print("10 - Salvar dados em arquivo (.txt)")
    print("11 - Carregar dados de arquivo (.txt)")
    print("12 - Gerar massa de testes")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_ocorrencia()
    elif opcao == "2":
        listar_ocorrencias()
    elif opcao == "3":
        atender_por_chegada()
    elif opcao == "4":
        atender_por_prioridade()
    elif opcao == "5":
        buscar_por_id()
    elif opcao == "6":
        buscar_por_nome_ou_tipo()
    elif opcao == "7":
        ordenar_ocorrencias()
    elif opcao == "8":
        ver_historico()
    elif opcao == "9":
        desfazer_ultima_acao()
    elif opcao == "10":
        salvar_em_txt()
    elif opcao == "11":
        carregar_de_txt()
    elif opcao == "12":
        gerar_massa_de_testes()
    elif opcao == "0":
        print("Saindo...")
        break
    else:
        print("Opção inválida.")
