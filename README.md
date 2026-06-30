# Sistema de Ocorrências Acadêmicas

Trabalho de AED2 - Grande Projeto Integrador.

## Como rodar

Precisa ter Python instalado.

```
python3 sistema_ocorrencias.py
```

Depois é só usar o menu digitando o número da opção.

## Sobre o ID

O ID de cada ocorrência é um número sequencial, gerado automaticamente a partir de um contador interno que começa em 1000 e incrementa a cada cadastro (igual ao exemplo do enunciado, "ID: 1042").

## Menu

1. Cadastrar ocorrência
2. Listar todas as ocorrências
3. Atender próxima ocorrência pela fila
4. Atender ocorrência de maior prioridade
5. Buscar ocorrência por ID
6. Buscar ocorrências por nome ou tipo
7. Ordenar ocorrências
8. Ver histórico de ações
9. Desfazer última ação
10. Salvar dados em arquivo (.txt)
11. Carregar dados de arquivo (.txt)
12. Gerar massa de testes
0. Sair

As opções 10, 11 e 12 são os desafios extras que escolhemos fazer (salvar/carregar em arquivo e gerar massa de testes).

## Perguntas obrigatórias

**Onde foi usada a fila?**
Na opção 3, atendimento por ordem de chegada. Cada ocorrência cadastrada entra no final da fila e é atendida na ordem em que chegou.

**Onde foi usada a pilha?**
No histórico de ações (opções 8 e 9). Toda vez que cadastra ou atende uma ocorrência, registra um texto na pilha. O desfazer remove o último item da pilha.

**Onde foi usada a árvore?**
Na busca por ID (opção 5). É uma árvore binária de busca comum, usando o ID numérico de cada ocorrência como chave de comparação.

**Onde foi usada a heap?**
No atendimento por prioridade (opção 4). É uma heap máxima feita na mão, com as funções de subir e descer, sem usar a biblioteca pronta do Python.

**Onde foi usada a hash table?**
Na busca por nome ou tipo (opção 6). A tabela tem um tamanho fixo e usa uma função hash que soma o valor das letras da chave para descobrir em qual posição guardar.

**Qual algoritmo de ordenação foi implementado?**
Bubble sort, feito na mão, sem usar `sort()` ou `sorted()`.

**Qual estrutura foi mais adequada para busca rápida?**
A hash table, porque a busca por nome ou tipo é praticamente direta, sem precisar percorrer tudo.

**Qual estrutura foi mais adequada para atendimento por prioridade?**
A heap, porque ela sempre mantém a ocorrência mais prioritária no topo, sem precisar ordenar a lista toda de novo a cada atendimento.

**Qual foi a maior dificuldade do grupo?**
Manter todas as estruturas atualizadas ao mesmo tempo. Toda vez que cadastra uma ocorrência, precisa lembrar de colocar ela na lista, na fila, na árvore, na heap e na hash table, e se esquecer de uma dessas partes as outras funcionalidades param de bater com a realidade.
