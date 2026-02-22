# Projeto de Agentes Inteligentes - Resgate em Marte

## 1. Descrição do Problema
Este projeto implementa um agente inteligente (Rover) capaz de navegar em um ambiente de Marte (grid 2D), desviar de obstáculos, coletar uma amostra alienígena e retornar à base.

A solução utiliza a arquitetura **Ambiente - Agente - Programa de Agente** conforme descrito em AIMA (Russell & Norvig), empregando o algoritmo de busca **A* (A-Star)** para o planejamento de caminho.

## 2. Estrutura do Projeto

```
/Projeto_Agentes_Inteligentes_IA
│
├── /project_agents   # Implementação do Agente e seu Programa
│   └── rover_agent.py
│
├── /env              # Implementação do Ambiente
│   └── mars_environment.py
│
├── /problems         # Especificação Formal do Problema (Subclasse de Problem)
│   └── rescue_problem.py
│
├── /tests            # Testes Automatizados
│   └── test_mission.py
│
├── main.py           # Script principal de execução
├── search.py         # Algoritmos de busca (Baseado no aima-python)
├── utils.py          # Utilitários (Baseado no aima-python)
└── README.md         # Documentação
```

## 3. Instruções de Execução

### Passo a Passo (Ambiente Virtual)

Siga estes passos para rodar o projeto utilizando o ambiente virtual configurado:

1. **Crie o ambiente virtual** (apenas na primeira vez):
   ```bash
   python3 -m venv .venv
   ```

2. **Ative o ambiente virtual**:
   No Linux/macOS:
   ```bash
   source .venv/bin/activate
   ```
   *Você verá que o prefixo `(.venv)` aparecerá no seu terminal.*

3. **Instale as dependências**:
   Garanta que todas as bibliotecas necessárias estejam instaladas:
   ```bash
   pip install -r requirements.txt
   ```

3. **Execute a Simulação**:
   Para ver o agente operando no ambiente:
   ```bash
   python main.py
   ```

4. **Execute os Testes**:
   Para validar a lógica do agente e do problema:
   ```bash
   python -m pytest tests/test_mission.py
   ```

5. **Desativar o ambiente (Opcional)**:
   Quando terminar, você pode sair do ambiente virtual com:
   ```bash
   deactivate
   ```

### Pré-requisitos Gerais
- Python 3.8+
- Bibliotecas listadas em `requirements.txt`

## 4. Especificação Formal do Problema (`rescue_problem.py`)
- **Estados**: Tupla `(x, y, has_sample)`.
- **Estado Inicial**: Agente na base `(0,0)`, sem amostra `False`.
- **Ações**: `{'UP', 'DOWN', 'LEFT', 'RIGHT'}`.
- **Modelo de Transição**: Move o agente e coleta a amostra se passar por ela.
- **Teste de Objetivo**: Estar em `(0,0)` com `has_sample=True`.
- **Custo de Caminho**: 1 por movimento.

## 5. Classificação do Ambiente (`mars_environment.py`)
- **Totalmente Observável**: O agente conhece sua posição exata e o status da amostra.
- **Determinístico**: Ações têm efeitos previsíveis (sem falhas).
- **Estático**: O mundo não muda espontaneamente (exceto ações do agente).
- **Discreto**: Grid finito, passos de tempo discretos.
- **Agente Único**: Apenas o Rover atua no cenário.

## 6. Algoritmos e Heurísticas

### Algoritmo Utilizado: A* (A-Star)
- Escolhido por ser completo e ótimo (dada uma heurística admissível).
- É mais eficiente que a Busca em Largura (BFS) para espaços de estados maiores, pois direciona a exploração para o objetivo.
- **Localização no código**: `agents/rover_agent.py` chama `search.astar_search`.

### Heurística: Distância Manhattan
- `h(n) = |x - x_alg| + |y - y_alg|`
- **Admissível**: Nunca superestima o custo real (o agente não pode andar na diagonal, então o caminho Manhattan é o menor possível ou igual ao real com obstáculos).
- **Consistente**: O custo real de um passo é 1, e a redução na heurística nunca excede 1.
- **Intuição**: Mede a distância "em L" até o objetivo, ideal para grids com movimentos cardeais.

### Algoritmos Não Utilizados
- **BFS (Busca em Largura)**: Garantiria a otimalidade, mas explora muitos estados irrelevantes, sendo mais custoso computacionalmente.
- **DFS (Busca em Profundidade)**: Não garante a solução ótima e pode entrar em loops (embora a implementação graph search evite loops, ainda não seria ótimo).
- **Greedy Best-First**: Rápido, mas não garante a solução ótima.
