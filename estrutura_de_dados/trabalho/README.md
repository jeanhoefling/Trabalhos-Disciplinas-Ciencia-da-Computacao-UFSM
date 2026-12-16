# Trabalho de Estrutura de Dados — Treap

Implementação de uma **Treap** em C, desenvolvida como trabalho da disciplina de Estrutura de Dados do curso de Ciência da Computação da Universidade Federal de Santa Maria (UFSM).

A Treap combina as propriedades de uma árvore de busca binária com as de um heap. Cada nó armazena um valor inteiro e uma prioridade aleatória: a organização por valores mantém a propriedade de busca binária, enquanto as prioridades orientam as rotações que ajudam a manter a estrutura da árvore.

## Funcionalidades

- **Busca:** verifica se um valor está presente na árvore.
- **Inserção:** adiciona valores inteiros, sem permitir duplicatas.
- **Remoção:** localiza e remove um valor, reorganizando a árvore para preservar suas propriedades.
- **Impressão textual:** exibe os nós com tabulações que representam seus níveis e informa valor e prioridade.
- **Visualização gráfica:** permite visualizar a estrutura da Treap usando a biblioteca Allegro 5.
- **Destruição:** libera os nós e a estrutura alocada para a árvore.

## Implementação

A estrutura é representada por nós ligados por ponteiros para os filhos esquerdo e direito. Cada nó contém:

- `valor`: chave inteira usada na ordenação da árvore de busca binária;
- `prio`: prioridade gerada aleatoriamente;
- `esq` e `dir`: ponteiros para os filhos.

As operações de inserção e remoção utilizam **rotações à esquerda e à direita** para manter as propriedades da Treap. A implementação também mantém a quantidade de elementos armazenados.

## Tecnologias

- Linguagem C
- Alocação dinâmica de memória
- Ponteiros e estruturas (`struct`)
- Recursividade
- Árvores binárias de busca
- Treap e rotações
- Allegro 5 (opcional, para visualização gráfica)

## Estrutura dos arquivos

```text
trabalho/
├── main.c      # Menu interativo e chamadas das operações
├── treap.c     # Implementação da estrutura e de suas operações
└── treap.h     # Interface pública do TAD Treap
```

## Compilação e execução

### Versão textual

Não exige a biblioteca Allegro:

```bash
gcc main.c treap.c -o treap
./treap
```

### Versão com visualização gráfica

Requer Allegro 5, incluindo os módulos de primitivas e fontes:

```bash
gcc -DUSAR_ALLEGRO main.c treap.c -o treap -lallegro_primitives -lallegro_font -lallegro
./treap
```

O programa inicia inserindo os valores de `1` a `64` e apresenta um menu para realizar buscas, inserções e remoções. Após as operações, a estrutura pode ser exibida graficamente (quando compilada com Allegro) e, ao encerrar, é apresentada também a impressão textual.

## Objetivo acadêmico

O trabalho exercita a implementação de uma estrutura de dados dinâmica, o uso de recursividade e ponteiros, e a compreensão de como rotações preservam as propriedades de uma árvore balanceada probabilisticamente.

---

**Autor:** Jean Hoefling  
**Curso:** Ciência da Computação — UFSM
