from agents import Environment

class MarsEnvironment(Environment):
    """
    Classificação do Ambiente (PEAS):
    
    1. Observabilidade: Totalmente Observável
       - O agente tem acesso ao estado completo do ambiente (sua localização e se tem a amostra) a cada passo.
       - justify: O método perceptual() retorna (agent.location, agent.has_sample), que é tudo o que define o estado relevante.
       
    2. Determinismo: Determinístico
       - O próximo estado do ambiente é determinado unicamente pelo estado atual e pela ação do agente.
       - justify: Não há incerteza, ventos aleatórios ou falhas nos motores na implementação atual.
       
    3. Dinamismo: Estático
       - O ambiente não muda enquanto o agente está deliberando.
       - justify: Obstáculos e amostra não se movem. O tempo não passa independentemente das ações do agente.
       
    4. Discretude: Discreto
       - O tempo é dividido em passos; as percepções e ações são discretas e finitas.
       - justify: Grid de coordenadas inteiras, ações fixas ('UP', 'DOWN', ...).
       
    5. Agentes: Agente Único
       - Apenas um rover operando no cenário.
       - justify: A lista self.agents contém apenas uma instância de MarsRover.
    """
    def __init__(self, width, height, obstacles, sample_loc):
        super().__init__()
        self.width = width
        self.height = height
        self.obstacles = obstacles # Lista de tuplas (x,y)
        self.sample_loc = sample_loc
        self.agents = []

    def thing_classes(self):
        return [] # Não usado para este simplificado

    def percept(self, agent):
        '''O agente "vê" o estado atual dele mesmo e do mapa'''
        # Retorna o estado atual do agente (localização)
        return agent.location, agent.has_sample

    def execute_action(self, agent, action):
        '''Atualiza o estado do mundo baseado na ação do agente'''
        x, y = agent.location
        
        if action == 'UP': y -= 1
        elif action == 'DOWN': y += 1
        elif action == 'LEFT': x -= 1
        elif action == 'RIGHT': x += 1
        
        # Verifica colisão (embora o agente deva evitar)
        if (x, y) not in self.obstacles:
            agent.location = (x, y)
            
        if agent.location == self.sample_loc:
            agent.has_sample = True

    def render(self):
        # Requisito 61: Imprimir o estado do ambiente
        print("-" * (self.width + 2))
        for y in range(self.height):
            line = "|"
            for x in range(self.width):
                if any(a.location == (x,y) for a in self.agents):
                    line += "R" # Rover
                elif (x,y) in self.obstacles:
                    line += "X" # Obstáculo
                elif (x,y) == self.sample_loc:
                    line += "S" # Amostra
                elif (x,y) == (0,0):
                    line += "B" # Base
                else:
                    line += "."
            print(line + "|")
        print("-" * (self.width + 2))