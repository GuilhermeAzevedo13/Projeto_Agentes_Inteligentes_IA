from search import Problem
from utils import distance

class MarsRescueProblem(Problem):
    """
    Especificação Formal do Problema: Resgate em Marte.
    
    1. Representação dos Estados:
       Uma tupla (x, y, has_sample) onde:
       - x, y: Coordenadas do agente no grid.
       - has_sample: Booleano indicando se o agente carrega a amostra.
       
    2. Estado Inicial:
       (x_inicial, y_inicial, False) -> Agente inicia em uma posição sem a amostra.
       
    3. Conjunto de Ações (Actions):
       {'UP', 'DOWN', 'LEFT', 'RIGHT'} -> Movimentos cardeais válidos dentro do grid e sem colisão.
       
    4. Modelo de Transição (Result):
       result(state, action) -> Novo estado (nx, ny, has_sample) após aplicar a ação.
       - O agente se move para a nova coordenada.
       - Se estiver sobre a amostra, 'has_sample' torna-se True automaticamente.
       
    5. Teste de Objetivo (Goal Test):
       O estado atual é (0, 0, True)? (Voltou à base COM a amostra).
       
    6. Custo de Caminho (Path Cost):
       Cada movimento tem custo 1. g(n) é o número de passos.
    """

    def __init__(self, initial, goal, map_grid, sample_loc, width=10, height=10):
        """
        initial: tupla (x, y, has_sample)
        goal: tupla (x, y, True)
        map_grid: lista de obstáculos (tuplas x,y)
        sample_loc: tupla (x, y) da amostra
        width: largura do grid
        height: altura do grid
        """
        super().__init__(initial, goal)
        self.map_grid = map_grid
        self.sample_loc = sample_loc
        self.width = width
        self.height = height

    def actions(self, state):
        x, y, _ = state
        possible_actions = []
        
        candidates = [
            ('UP', (x, y - 1)), ('DOWN', (x, y + 1)),
            ('LEFT', (x - 1, y)), ('RIGHT', (x + 1, y))
        ]
        
        for action, (nx, ny) in candidates:
            # Verifica limites do mapa usando width/height
            if 0 <= nx < self.width and 0 <= ny < self.height:
                if (nx, ny) not in self.map_grid: # Não é obstáculo
                    possible_actions.append(action)
        return possible_actions

    def result(self, state, action):
        x, y, has_sample = state
        nx, ny = x, y
        
        if action == 'UP': ny -= 1
        elif action == 'DOWN': ny += 1
        elif action == 'LEFT': nx -= 1
        elif action == 'RIGHT': nx += 1
        
        # Lógica de transição: estado sucessor
        # Se passar pela amostra, pega ela automaticamente
        new_has_sample = has_sample
        if (nx, ny) == self.sample_loc:
            new_has_sample = True
            
        return (nx, ny, new_has_sample)

    def goal_test(self, state):
        # Objetivo: Estar na base (0,0) COM a amostra
        return state == (0, 0, True)

    def path_cost(self, c, state1, action, state2):
        # Custo uniforme = 1 por passo
        return c + 1

    def h(self, node):
        """
        Heurística Admissível e Consistente: Distância Manhattan.
        h(n) = Distância(Agente, Objetivo Intermediário)
        
        Se não tem amostra:
          Objetivo Intermediário = Local da Amostra
          h(n) = Dist(Agente, Amostra) + Dist(Amostra, Base)
          
        Se tem amostra:
          Objetivo Intermediário = Base (0,0)
          h(n) = Dist(Agente, Base)
        """
        x, y, has_sample = node.state
        sx, sy = self.sample_loc
        gx, gy = 0, 0 # Base
        
        if not has_sample:
            # Distância até a amostra + Distância da amostra até a base
            return (abs(x - sx) + abs(y - sy)) + (abs(sx - gx) + abs(sy - gy))
        else:
            # Distância direta até a base
            return abs(x - gx) + abs(y - gy)