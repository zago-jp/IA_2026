import argparse
from search_base import SearchProblem, SearchAlgorithm, State
from map_util import CityMap, GeoLocation, create_bg_map, location_from_tag, read_map, print_path, compute_distance
from visualization import plot_map
from typing import Iterator
from ucs import UniformCostSearch
from a_start import AStar

from time import perf_counter

#---------------- Problema de menor caminho entre duas localizações ---------------#
class ShortestPathProblem(SearchProblem):
    # Construtor
    def __init__(self, start_location: str, end_location: str, city_map: CityMap):
        # Inicializa o problema com estado inicial e estado objetivo
        super().__init__(initial_state=State(start_location), goal_state=State(end_location))
        self.city_map = city_map        # Mapa com distâncias e coordenadas geográficas

    # Gera os sucessores do estado atual
    def successors(self, state: State) -> Iterator[tuple[State, str, float]]:
        # Percorre todos os vizinhos conectados ao local atual
        for neighbor, distance in self.city_map.distances[state.location].items():
            
            # Retorna o próximo estado, a ação e o custo do deslocamento
            yield State(location=neighbor), neighbor, distance
        
    # h(n) = distância em linha reta entre o estado atual e o objetivo
    def h(self, state: State) -> float:
        # Coordenadas do estado atual
        geo_actual = self.city_map.geo_locations[state.location]
        
        # Coordenadas do estado objetivo
        geo_goal  = self.city_map.geo_locations[self.goal_state.location]
        
        # Estimativa heurística baseada na distância geográfica
        return compute_distance(geo_actual, geo_goal)

#---------------- Testes e visualização dos resultados ---------------#
if __name__ == "__main__":
    
    parser = argparse.ArgumentParser(description="Calcular a rota da Biblioteca da UFMT até Madre Marta.")
    parser.add_argument("--algoritmo", choices=("ucs", "astar"), default="ucs")
    parser.add_argument("--sem-mapa", action="store_true", help="Exibir o resumo sem abrir o mapa ou gravar o trajeto.")
    args = parser.parse_args()

    # Cria o mapa de Barra do Garças
    city_map = create_bg_map()
    
    # Define os pontos inicial e final do exemplo
    start = location_from_tag("landmark=ufmt-biblioteca", city_map)
    end = location_from_tag("landmark=madre-marta", city_map)
    
    # Cria o problema de menor caminho
    problem = ShortestPathProblem(start_location=start, end_location=end, city_map=city_map)
    
    busca = UniformCostSearch() if args.algoritmo == "ucs" else AStar()
    inicio = perf_counter()
    busca.solve(problem)
    duracao = perf_counter() - inicio
    if busca.path_cost is None:
        raise SystemExit("Nenhuma rota encontrada.")

    print(f"Algoritmo: {args.algoritmo} | Custo: {busca.path_cost:.2f} m | "
          f"Estados explorados: {busca.num_states_explored} | Busca: {duracao * 1000:.2f} ms")
    if not args.sem_mapa:
        caminho = [start] + busca.actions
        print_path(caminho, [], city_map)
        plot_map(city_map, caminho, waypoint_tags=[], map_name="Shortest Path Visualization")
