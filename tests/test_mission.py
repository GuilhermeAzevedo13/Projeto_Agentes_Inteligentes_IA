import pytest
from problems.rescue_problem import MarsRescueProblem
from search import astar_search

def test_reach_sample_and_return():
    # Cenário simples sem obstáculos
    # Rover em (0,0), Amostra em (2,0). Custo esperado: 2 ir + 2 voltar = 4
    obstacles = []
    sample = (2, 0)
    # Passando width/height explicitamente
    p = MarsRescueProblem((0,0,False), None, obstacles, sample, width=10, height=10)
    
    node = astar_search(p)
    solution = node.solution()
    
    assert len(solution) == 4
    assert solution == ['RIGHT', 'RIGHT', 'LEFT', 'LEFT']

def test_avoid_obstacle():
    # Obstáculo no caminho direto
    obstacles = [(1, 0)]
    sample = (2, 0)
    p = MarsRescueProblem((0,0,False), None, obstacles, sample, width=10, height=10)
    
    node = astar_search(p)
    # Deve desviar (por exemplo, descer, direita, direita, subir...)
    assert len(node.solution()) > 4

def test_impossible_mission():
    # Amostra cercada por obstáculos
    obstacles = [(1,0), (0,1), (1,1)] # Bloqueia (0,0) de sair para (2,0) em um grid restrito?
    # Melhor: cercar a amostra em (2,2)
    sample = (2, 2)
    obstacles = [
        (2,1), (2,3), (1,2), (3,2)
    ]
    p = MarsRescueProblem((0,0,False), None, obstacles, sample, width=10, height=10)
    
    node = astar_search(p)
    assert node is None # Não encontrou solução

def test_sample_at_base():
    # Amostra já está na base (0,0), só precisa pegar (transição automática) e "estar" na base
    # Se começar em 0,0 sem amostra, e a amostra está em 0,0.
    sample = (0, 0)
    # Rover começa em (0,0)
    p = MarsRescueProblem((0,0,False), None, [], sample, width=10, height=10)
    
    node = astar_search(p)
    # Esperado: Sair e voltar para "acionar" o trigger de pegar a amostra
    # Ex: RIGHT, LEFT
    solution = node.solution()
    assert len(solution) >= 2
    assert solution[-1] in ['UP', 'DOWN', 'LEFT', 'RIGHT'] # Última ação deve levar de volta a (0,0)
 