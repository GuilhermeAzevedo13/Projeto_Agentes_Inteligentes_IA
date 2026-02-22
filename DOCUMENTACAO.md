# Documentação Técnica – Projeto de Agentes Inteligentes: Resgate em Marte

> **Disciplina:** Inteligência Artificial  
> **Referência:** Russell & Norvig – *Artificial Intelligence: A Modern Approach (AIMA)*  
> **Repositório aima-python:** https://github.com/aimacode/aima-python

---

## Sumário

1. [Objetivo do Projeto](#1-objetivo-do-projeto)
2. [Estrutura do Projeto](#2-estrutura-do-projeto)
3. [Especificação Formal do Problema](#3-especificação-formal-do-problema)
4. [Classificação do Ambiente](#4-classificação-do-ambiente)
5. [Arquitetura Ambiente – Agente – Programa de Agente](#5-arquitetura-ambiente--agente--programa-de-agente)
6. [Uso do Repositório aima-python](#6-uso-do-repositório-aima-python)
7. [Algoritmos de Busca e Heurísticas](#7-algoritmos-de-busca-e-heurísticas)
8. [Testes Automatizados e Visualização](#8-testes-automatizados-e-visualização)
9. [Como Executar](#9-como-executar)
10. [Exemplo de Saída (Simulação Real)](#10-exemplo-de-saída-simulação-real)
11. [Verificação dos Critérios de Avaliação](#11-verificação-dos-critérios-de-avaliação)

---

## 1. Objetivo do Projeto

O projeto implementa um **agente inteligente autônomo (Rover)** capaz de:

1. Navegar em um ambiente marciano representado como um grid 2D (10×10).
2. Desviar de obstáculos (`X`) espalhados pelo mapa.
3. Localizar e coletar uma amostra alienígena (`S`).
4. Retornar à base (`B`) em `(0,0)` com a amostra coletada.

O agente utiliza o algoritmo de busca **A\* (A-Star)** internamente, dentro do seu programa de agente, para planejar a rota completa antes de executar qualquer movimento. O problema proposto é **original**, não constando entre os exemplos do livro AIMA nem no repositório aima-python.

---

## 2. Estrutura do Projeto

```
/Projeto_Agentes_Inteligentes_IA
│
├── /project_agents          # Implementação do Agente e seu Programa
│   └── rover_agent.py       #   classe MarsRover (subclasse de Agent)
│
├── /env                     # Implementação do Ambiente
│   └── mars_environment.py  #   classe MarsEnvironment (subclasse de Environment)
│
├── /problems                # Especificação Formal do Problema
│   └── rescue_problem.py    #   classe MarsRescueProblem (subclasse de Problem)
│
├── /tests                   # Testes Automatizados (pytest)
│   └── test_mission.py
│
├── main.py                  # Script principal de execução
├── search.py                # Algoritmos de busca (aima-python)
├── utils.py                 # Utilitários (aima-python)
├── agents.py                # Classes Agent e Environment (aima-python)
└── README.md                # Instruções de execução
```

---

## 3. Especificação Formal do Problema

> **Localização no código:** [`problems/rescue_problem.py`](./problems/rescue_problem.py) — classe `MarsRescueProblem`

A especificação segue o modelo clássico do AIMA, com todos os 6 elementos obrigatórios implementados e claramente mapeados ao código:

### 3.1 Representação dos Estados

```python
# Tupla (x, y, has_sample)
# x, y      → coordenadas do Rover no grid
# has_sample → booleano: True se o Rover já coletou a amostra
estado = (3, 5, False)   # Rover em (3,5) sem amostra
estado = (0, 0, True)    # Rover na base COM amostra → objetivo!
```

O estado captura **tudo que é necessário** para decidir a próxima ação: posição e status da amostra.

### 3.2 Estado Inicial

```python
# Em rover_agent.py, dentro do método program():
initial_state = (current_loc[0], current_loc[1], has_sample)
# → Na simulação padrão: (0, 0, False)
# Rover inicia na base (canto superior esquerdo) sem a amostra.
```

### 3.3 Conjunto de Ações

```python
# Em rescue_problem.py, método actions(state):
candidates = [
    ('UP',    (x, y - 1)),
    ('DOWN',  (x, y + 1)),
    ('LEFT',  (x - 1, y)),
    ('RIGHT', (x + 1, y))
]
# Ações filtradas: apenas movimentos dentro do grid e sem obstáculos são válidos.
```

As 4 ações cardeais são verificadas dinamicamente: uma ação só é incluída se a célula destino estiver dentro dos limites do grid (0 ≤ x < 10, 0 ≤ y < 10) e não for um obstáculo.

### 3.4 Modelo de Transição — `result(s, a)`

```python
# Em rescue_problem.py, método result(state, action):
def result(self, state, action):
    x, y, has_sample = state
    # aplica movimento:
    if action == 'UP':    ny = y - 1
    elif action == 'DOWN': ny = y + 1
    # ...
    # transição automática ao coletar amostra:
    new_has_sample = has_sample
    if (nx, ny) == self.sample_loc:
        new_has_sample = True          # coleta automática ao passar pela amostra
    return (nx, ny, new_has_sample)
```

### 3.5 Teste de Objetivo — `goal_test`

```python
# Em rescue_problem.py:
def goal_test(self, state):
    return state == (0, 0, True)   # base + amostra coletada
```

### 3.6 Custo de Caminho — `path_cost`

```python
# Em rescue_problem.py:
def path_cost(self, c, state1, action, state2):
    return c + 1    # cada movimento tem custo uniforme = 1
```

O custo total de um caminho é simplesmente o número de passos percorridos.

---

## 4. Classificação do Ambiente

> **Localização no código:** [`env/mars_environment.py`](./env/mars_environment.py) — docstring da classe `MarsEnvironment`

O ambiente é classificado segundo os critérios do AIMA:

| Critério | Classificação | Justificativa no Código |
|---|---|---|
| **Observabilidade** | **Totalmente Observável** | `percept()` retorna `(agent.location, agent.has_sample)` — o agente conhece seu estado completo a cada passo |
| **Determinismo** | **Determinístico** | `execute_action()` tem resultado único e previsível; sem aleatoriedade |
| **Dinamismo** | **Estático** | Obstáculos e amostra não se movem; o ambiente não muda entre as ações do agente |
| **Discretude** | **Discreto** | Grid de coordenadas inteiras, passos de tempo discretos, conjunto finito de ações |
| **Agentes** | **Agente Único** | `self.agents` contém apenas uma instância de `MarsRover` |

---

## 5. Arquitetura Ambiente – Agente – Programa de Agente

> **Localização:** `env/`, `project_agents/`, `main.py`

### 5.1 O Ambiente (`MarsEnvironment`)

O ambiente é responsável por:
- **Manter o estado do mundo:** grid, obstáculos, posição da amostra.
- **Fornecer percepções ao agente:** método `percept(agent)` retorna `(localização, tem_amostra)`.
- **Executar as ações do agente:** método `execute_action(agent, action)` move o Rover e aplica a lógica de coleta da amostra.
- **Visualizar o estado atual:** método `render()` imprime o grid no terminal a cada passo.

```
Legenda do render():
  R = Rover (Agente)
  B = Base (0,0) — exibida quando o Rover está em outro lugar
  X = Obstáculo
  S = Amostra (se não coletada)
  . = Célula livre
```

### 5.2 O Agente (`MarsRover`)

O `MarsRover` é uma entidade inserida no ambiente. Ele possui:
- **Estado interno:** `self.location`, `self.has_sample`, `self.plan` (fila de ações).
- **Conhecimento do mundo:** `self.map_obstacles`, `self.sample_loc` (para formular o problema).

### 5.3 O Programa de Agente

O programa de agente é a função `program(percept)` dentro de `MarsRover`. Ela implementa o ciclo completo:

```
PERCEPÇÃO → DELIBERAÇÃO → AÇÃO
```

```python
def program(self, percept):
    current_loc, has_sample = percept   # 1. Recebe percepção

    if not self.plan:                   # 2. Plano vazio? Precisa deliberar
        # Formula o problema com o estado atual
        problem = MarsRescueProblem(initial_state, goal_state, ...)
        
        # Executa A* para encontrar o plano completo
        goal_node = astar_search(problem, h=problem.h)
        self.plan = goal_node.solution()  # ex: ['DOWN', 'RIGHT', 'RIGHT', ...]

    action = self.plan.pop(0)           # 3. Retorna próxima ação do plano
    return action
```

> ⚠️ **Ponto crítico do projeto:** O A\* é um *instrumento* do programa de agente — ele é chamado DENTRO da função `program()` para gerar um plano. O agente não é o algoritmo de busca; o algoritmo é usado para decidir o que fazer.

### 5.4 Fluxo de Execução (Loop em `main.py`)

```
main.py
  │
  ├─ Cria MarsEnvironment(10×10, obstáculos, amostra)
  ├─ Cria MarsRover(obstáculos, amostra)
  ├─ Adiciona Rover ao Ambiente na posição (0,0)
  │
  └─ Loop (max 50 passos):
       │
       ├─ mars.step()   ← o ambiente chama:
       │     │
       │     ├─ percept(rover)          → retorna (localização, tem_amostra)
       │     ├─ rover.program(percept)  → retorna ação ('DOWN', 'RIGHT'...)
       │     └─ execute_action(rover, ação) → atualiza estado do mundo
       │
       ├─ mars.render()  ← imprime o grid no terminal
       │
       └─ Verifica condição de sucesso: rover em (0,0) COM amostra → FIM
```

---

## 6. Uso do Repositório aima-python

O projeto utiliza **diretamente** as classes base do repositório `aima-python`, criando subclasses sempre que necessário:

| Classe aima-python | Subclasse criada | Arquivo |
|---|---|---|
| `Environment` | `MarsEnvironment` | `env/mars_environment.py` |
| `Agent` | `MarsRover` | `project_agents/rover_agent.py` |
| `Problem` | `MarsRescueProblem` | `problems/rescue_problem.py` |
| `astar_search` | *(usada diretamente)* | `project_agents/rover_agent.py` |

Nenhuma estrutura do aima-python foi reescrita do zero. Os arquivos `search.py`, `utils.py` e `agents.py` são os originais do repositório.

---

## 7. Algoritmos de Busca e Heurísticas

### 7.1 Algoritmo Utilizado: A\* (A-Star)

**Chamada no código:**
```python
# Em rover_agent.py:
goal_node = astar_search(problem, h=problem.h)
```

**Por que A\*?**
- **Completo:** Se existe solução, A\* a encontra.
- **Ótimo:** Com uma heurística admissível, A\* garante encontrar o caminho de menor custo.
- **Eficiente:** Direciona a busca para o objetivo usando a heurística, explorando menos estados do que BFS ou DFS.

### 7.2 Heurística: Distância Manhattan Bidirecional

```python
# Em rescue_problem.py, método h(node):
def h(self, node):
    x, y, has_sample = node.state
    sx, sy = self.sample_loc    # posição da amostra
    gx, gy = 0, 0               # base

    if not has_sample:
        # Distância até a amostra + Distância da amostra até a base
        return (abs(x - sx) + abs(y - sy)) + (abs(sx - gx) + abs(sy - gy))
    else:
        # Distância direta até a base
        return abs(x - gx) + abs(y - gy)
```

**Análise da heurística:**
- **Admissível:** Nunca superestima. O agente só se move em 4 direções cardeais, então a distância Manhattan é o custo mínimo possível sem obstáculos — qualquer caminho real com obstáculos só pode ser igual ou maior.
- **Consistente (Monótona):** Para qualquer estado `n` e seu sucessor `n'`, `h(n) ≤ custo(n, n') + h(n')`. Como cada passo custa 1 e a heurística Manhattan diminui no máximo 1 por passo, a consistência é garantida.
- **Bidirecional:** Quando o Rover ainda não tem a amostra, a heurística considera o caminho completo: ir até a amostra E voltar à base, tornando-a mais informada.

### 7.3 Algoritmos Não Utilizados e Justificativas

| Algoritmo | Por que não foi utilizado |
|---|---|
| **BFS (Busca em Largura)** | Garante otimalidade, mas explora estados em todas as direções igualmente, sem direcionamento. Para um grid 10×10, explora muitos estados desnecessários. Sem heurística, é custoso. |
| **DFS (Busca em Profundidade)** | Não garante solução ótima. Pode explorar caminhos muito longos antes de encontrar a solução, mesmo na versão *graph search* que evita loops. |
| **Greedy Best-First** | Rápido, mas não garante o caminho de menor custo — pode encontrar uma rota longa se a heurística "enganar" o algoritmo na presença de obstáculos. |

---

## 8. Testes Automatizados e Visualização

> **Localização:** [`tests/test_mission.py`](./tests/test_mission.py)

### 8.1 Testes com pytest

O projeto inclui **4 casos de teste** automatizados:

| Teste | Cenário | O que valida |
|---|---|---|
| `test_reach_sample_and_return` | Grid limpo, amostra em (2,0) | Solução ótima com 4 passos: `RIGHT, RIGHT, LEFT, LEFT` |
| `test_avoid_obstacle` | Obstáculo em (1,0), amostra em (2,0) | A\* encontra rota alternativa com mais de 4 passos |
| `test_impossible_mission` | Amostra completamente cercada por obstáculos | A\* retorna `None` (sem solução) |
| `test_sample_at_base` | Amostra em (0,0) (na base) | Agente deve sair e voltar para acionar a coleta |

**Como executar:**
```bash
python -m pytest tests/test_mission.py -v
```

### 8.2 Visualização — método `render()`

O método `render()` em `MarsEnvironment` imprime o estado do grid a cada passo:

```
------------
|B.........|
|.XX.......|
|.X........|
|..........|
|R.........|     ← Rover na posição (0,4)
|.....XX...|
|.....X....|
|..........|
|........S.|     ← Amostra em (8,8)
|..........|
------------
```

---

## 9. Como Executar

### Pré-requisitos
- Python 3.8+
- pip

### Passo a Passo

```bash
# 1. Clone o repositório
git clone https://github.com/GuilhermeAzevedo13/Projeto_Agentes_Inteligentes_IA.git
cd Projeto_Agentes_Inteligentes_IA

# 2. Crie o ambiente virtual (apenas na primeira vez)
python3 -m venv .venv

# 3. Ative o ambiente virtual
source .venv/bin/activate       # Linux / macOS

# 4. Instale as dependências
pip install -r requirements.txt

# 5. Execute a simulação
python main.py

# 6. Execute os testes automatizados
python -m pytest tests/test_mission.py -v

# 7. Desative o ambiente (opcional)
deactivate
```

---

## 10. Exemplo de Saída (Simulação Real)

Saída obtida ao executar `python main.py` com o cenário padrão (obstáculos em `[(1,1),(1,2),(2,1),(5,5),(6,5),(5,6)]`, amostra em `(8,8)`):

```
Iniciando Simulação Mars Rover...
------------
|R.........|
|.XX.......|
|.X........|
|..........|
|..........|
|.....XX...|
|.....X....|
|..........|
|........S.|
|..........|
------------
Agente: Formulando problema e buscando solução...
Agente: Plano encontrado com 32 passos.

Passo 1: Ação tomada.
...
Passo 16: Ação tomada.
------------        ← Rover chega em (8,8): amostra coletada!
|B.........|
|.XX.......|
...
|........R.|
|..........|
------------

Passo 32: Ação tomada.
------------        ← Rover retorna à base (0,0)
|R.........|
|.XX.......|
...
------------

SUCESSO! Missão cumprida.
```

O plano de 32 passos é **ótimo** dado o cenário: o A\* garante que nenhum caminho mais curto existe para ir à amostra em (8,8) desviando dos dois grupos de obstáculos e retornar à base.

---

## 11. Verificação dos Critérios de Avaliação

Checklist completo dos requisitos do enunciado:

| Requisito | Status | Onde está implementado |
|---|---|---|
| ✅ Especificação Formal do Problema (estados, ações, objetivo) | **Completo** | `problems/rescue_problem.py` — classe `MarsRescueProblem` |
| ✅ Mapeamento explícito do código ao problema | **Completo** | Docstrings detalhadas em `rescue_problem.py` e `mars_environment.py` |
| ✅ Classificação do Ambiente (5 critérios AIMA) | **Completo** | Docstring de `MarsEnvironment` com justificativas por critério |
| ✅ Arquitetura Ambiente – Agente – Programa de Agente | **Completo** | Separação em 3 módulos: `env/`, `project_agents/`, `problems/` |
| ✅ Algoritmo de busca **dentro** do programa de agente | **Completo** | `astar_search` chamado dentro de `rover_agent.program()` |
| ✅ Uso das classes base do aima-python | **Completo** | `Agent`, `Environment`, `Problem`, `astar_search` importados e subclassificados |
| ✅ Heurística definida, com análise de admissibilidade | **Completo** | Método `h()` em `rescue_problem.py` com distância Manhattan bidirecional |
| ✅ Justificativa dos algoritmos não utilizados | **Completo** | Seção 7.3 desta documentação + README.md |
| ✅ Testes automatizados com pytest | **Completo** | 4 testes em `tests/test_mission.py` |
| ✅ Visualização com `render()` a cada passo | **Completo** | Método `render()` em `MarsEnvironment`, chamado em `main.py` |
| ✅ Estrutura mínima de diretórios (`/env`, `/agents`, `/problems`, `/tests`) | **Completo** | Estrutura de pastas presente no repositório |
| ✅ README com instruções de execução | **Completo** | `README.md` atualizado com todos os passos |
| ✅ Problema original (não está no AIMA nem no aima-python) | **Completo** | "Resgate em Marte" é um problema inédito |
