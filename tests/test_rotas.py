import unittest

from a_start import AStar
from search_base import SearchProblem, State
from ucs import UniformCostSearch


class GrafoPequeno(SearchProblem):
    arestas = {"A": {"C": 8, "B": 1}, "B": {"C": 2}, "C": {}}

    def successors(self, state):
        for destino, custo in self.arestas[state.location].items():
            yield State(destino), destino, custo

    def h(self, state):
        return {"A": 2, "B": 1, "C": 0}[state.location]


class TestRotas(unittest.TestCase):
    def test_menor_caminho(self):
        problema = GrafoPequeno(State("A"), State("C"))
        for algoritmo in (UniformCostSearch(), AStar()):
            with self.subTest(algoritmo=type(algoritmo).__name__):
                algoritmo.solve(problema)
                locais = [estado.location for estado in algoritmo.states]
                self.assertEqual(locais, ["A", "B", "C"])
                self.assertEqual(algoritmo.actions, locais[1:])
                custo = sum(problema.arestas[a][b] for a, b in zip(locais, locais[1:]))
                self.assertEqual(custo, 3)
                self.assertEqual(algoritmo.path_cost, custo)
