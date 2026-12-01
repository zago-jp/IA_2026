# Planejamento de rotas em Barra do Garças

Projeto da disciplina de Inteligência Artificial da UFMT. Usa dados viários do OpenStreetMap para estudar duas estratégias de busca de menor caminho e exibir o trajeto em um mapa interativo.

- **UCS (busca de custo uniforme)** prioriza o custo acumulado `g(n)`.
- **A\*** prioriza `g(n) + h(n)`, com uma estimativa de distância geográfica em linha reta até o destino.
- **Rotas com paradas** calculam um caminho para cada trecho consecutivo, mantendo a ordem escolhida pelo usuário.

![Mapa do trajeto calculado pelo A* entre a Biblioteca da UFMT e Madre Marta](docs/rota-biblioteca-madre-marta.svg)

## Instalação

Com Python 3.12 ou superior, execute a partir da raiz:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

No PowerShell, ative o ambiente com `.\.venv\Scripts\Activate.ps1` no lugar de `source`.

## Execução

Para conhecer o projeto, abra o [mapa de exemplo](docs/rota-biblioteca-madre-marta.svg). Para explorar o trajeto interativamente depois da instalação, execute `python visualization.py --path-file path.json` a partir da raiz. O comando usa os dados viários que acompanham o projeto.

| Modo | Comando |
| --- | --- |
| Rota de exemplo com origem e destino fixos | `python trab-parte1.py` |
| Menu interativo para escolher origem, paradas e algoritmo | `python trab-parte2.py` |
| Abrir o mapa com o trajeto de exemplo do JSON | `python visualization.py --path-file path.json` |

**Rota com paradas.** No menu, use **1** para escolher a origem e **2** para inserir cada parada. A última parada é o destino. Para refazer o exemplo ilustrado, escolha `ufmt-biblioteca` como origem e `madre-marta` como única parada. Use **4 → 2** para selecionar A* e **0** para calcular a rota e abrir o mapa.

**Rota fixa.** A origem e o destino do exemplo estão no bloco principal de [`trab-parte1.py`](trab-parte1.py). Para executar com A*, selecione `Algoritmo = 2` na sua cópia local. Consulte os pontos disponíveis em [`data/bg-landmarks.json`](data/bg-landmarks.json).

**Estado do UCS.** Os dois programas iniciam com UCS selecionado. No primeiro vizinho, [`ucs.py`](ucs.py) atribui o estado a `fiho` e consulta `filho`, um nome indefinido. A expansão termina com `NameError`. Para executar uma busca na versão atual, selecione A*. A visualização do trajeto já salvo em `path.json` independe do algoritmo.

## Resultados do A*

Origem em todas as rotas: Biblioteca da UFMT. O tempo é a mediana de cinco execuções em Python 3.12, medindo a busca sem carregar o mapa ou renderizar a visualização.

| Destino | Custo (m) | Nós explorados | Tempo mediano (ms) |
| --- | ---: | ---: | ---: |
| Madre Marta | 6.458,25 | 653 | 2,84 |
| Águas Quentes | 12.498,63 | 4.553 | 22,61 |
| Fórum | 5.883,77 | 1.452 | 6,67 |
| Prefeitura | 6.086,43 | 595 | 2,60 |
| Banco do Brasil | 6.137,44 | 347 | 1,36 |

## Estrutura

| Arquivo | Papel |
| --- | --- |
| [`ucs.py`](ucs.py) e [`a_start.py`](a_start.py) | Algoritmos de busca |
| [`trab-parte1.py`](trab-parte1.py) e [`trab-parte2.py`](trab-parte2.py) | Busca ponto a ponto e busca com paradas |
| [`map_util.py`](map_util.py) e [`data/`](data/) | Leitura do mapa em formato PBF, construção do grafo e pontos de interesse |
| [`visualization.py`](visualization.py) | Visualização com Plotly |
| [Relatório acadêmico](Relatório_Trabalho_IA_2026.pdf) | Metodologia e resultados do trabalho original |

Dados cartográficos de [OpenStreetMap](https://www.openstreetmap.org/copyright).
