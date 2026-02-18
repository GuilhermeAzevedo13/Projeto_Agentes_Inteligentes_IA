from env.mars_environment import MarsEnvironment
from project_agents.rover_agent import MarsRover
import time

def main():
    # Configuração do Cenário
    obstacles = [(1, 1), (1, 2), (2, 1), (5, 5), (6, 5), (5, 6)]
    sample_pos = (8, 8)
    
    # 1. Criar Ambiente
    mars = MarsEnvironment(10, 10, obstacles, sample_pos)
    
    # 2. Criar Agente
    rover = MarsRover(obstacles, sample_pos)
    
    # 3. Adicionar Agente ao Ambiente
    mars.add_thing(rover, (0, 0))
    
    print("Iniciando Simulação Mars Rover...")
    mars.render()
    
    # Loop de Execução (Passo a Passo)
    steps = 0
    max_steps = 50
    
    while steps < max_steps:
        # Verifica se objetivo foi atingido (Base + Amostra)
        if rover.location == (0,0) and rover.has_sample:
            print("\nSUCESSO! Missão cumprida.")
            break
            
        # O ambiente roda um passo (agente percebe -> pensa -> age)
        mars.step()
        
        # Visualização
        print(f"\nPasso {steps+1}: Ação tomada.")
        mars.render()
        time.sleep(0.5) # Pausa para ver o vídeo
        steps += 1

if __name__ == "__main__":
    main()