from agents import Agent
from search import astar_search
from problems.rescue_problem import MarsRescueProblem

class MarsRover(Agent):
    def __init__(self, map_obstacles, sample_loc):
        super().__init__(self.program)
        self.location = (0, 0)
        self.has_sample = False
        self.plan = [] # Fila de ações
        
        # Conhecimento do Agente sobre o mundo (para formular o problema)
        self.map_obstacles = map_obstacles
        self.sample_loc = sample_loc

    def program(self, percept):
        """
        Programa de Agente (Agent Program):
        
        Função que mapeia Percepção -> Ação.
        [P] -> [A]
        
        Arquitetura:
        1. Recebe percepção do Ambiente (localização, tem_amostra).
        2. Atualiza modelo interno (já implícito no estado do objeto).
        3. Se não tem um plano (sequência de ações) em execução:
           a. Formula um Problema (Estado Inicial, Objetivo, Transição).
           b. Executa um Algoritmo de Busca (A*) para encontrar a solução.
           c. Armazena a solução como um plano.
        4. Retorna a próxima ação do plano para ser executada no Ambiente.
        
        Nota: O algoritmo de busca (A*) é um *meio* utilizado pelo programa do agente
        para decidir o que fazer, não é o agente em si.
        """
        current_loc, has_sample = percept
        
        # Se o plano está vazio, precisamos formular um novo problema e buscar
        if not self.plan:
            print("Agente: Formulando problema e buscando solução...")
            
            # 1. Formular Problema (Estado inicial é o atual)
            # Nota: O agente usa seu conhecimento interno (self.map_obstacles) 
            # para formular o problema, simulando um mapa mental.
            initial_state = (current_loc[0], current_loc[1], has_sample)
            goal_state = (0, 0, True) # O objetivo final é sempre base+amostra
            
            problem = MarsRescueProblem(
                initial_state, 
                goal_state, 
                self.map_obstacles, 
                self.sample_loc
            )
            
            # 2. Executar Busca (A*)
            # Nota: astar_search retorna um 'Node', precisamos do caminho de ações
            goal_node = astar_search(problem, h=problem.h)
            
            if goal_node:
                self.plan = goal_node.solution() # Lista de ações ['DOWN', 'RIGHT'...]
                print(f"Agente: Plano encontrado com {len(self.plan)} passos.")
            else:
                return None # Falha/Parado

        # 3. Executar Ação
        if self.plan:
            action = self.plan.pop(0) # Pega a primeira ação da lista
            return action
        
        return None