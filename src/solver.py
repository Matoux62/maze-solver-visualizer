from enum import Enum, auto
from structures import *
import time

class Solver:

    def __init__(self, labyrinthe):
        self.__labyrinthe = labyrinthe

        self.__current_pile = Pile()
        self.__current_file = File()
        self.__animation_help = []
        self.__visited = []
        self.__result = []

    def get_animation_help(self):
        return self.__animation_help

    def get_result(self):
        return self.__result

    def reset(self):
        self.__current_pile = Pile()
        self.__current_file = File()
        self.__visited = []
        self.__animation_help = []
        self.__result = []

    def dfs(self, stats):
        start_time = time.perf_counter()
        explored = 0
        entree = self.__labyrinthe.trouve_entree()
        sortie = self.__labyrinthe.trouve_sortie()
        self.__current_pile.empiler(entree)

        while not self.__current_pile.est_vide():
            explored += 1
            flag = False
            case = self.__current_pile.sommet()
            self.__visited.append(case)
            if case == sortie:
                self.__animation_help.pop()
                self.__result = self.__current_pile.format_tab()
                break
            for voisin in self.__labyrinthe.voisins(case[0], case[1]):
                if voisin not in self.__visited:
                    self.__current_pile.empiler(voisin)
                    self.__animation_help.append(("push", voisin))
                    flag = True
                    break
            if not flag:
                case = self.__current_pile.depiler()
                self.__animation_help.append(("pop", case))

        self.__result = self.__current_pile.format_tab()

        stats["time"] = time.perf_counter() - start_time
        stats["length"] = len(self.__result)
        stats["explored"] = explored

    def bfs(self, stats):
        start_time = time.perf_counter()
        explored = 0
        entree = self.__labyrinthe.trouve_entree()
        sortie = self.__labyrinthe.trouve_sortie()

        visites = [entree]
        predecesseurs = {entree: None}
        trouve = False

        self.__current_file.enfiler(entree)
        self.__animation_help.append(("push", entree))

        while not self.__current_file.est_vide():
            case = self.__current_file.defiler()
            explored += 1

            if case == sortie:
                trouve = True
                break

            for voisin in self.__labyrinthe.voisins(case[0], case[1]):
                if voisin not in visites:
                    visites.append(voisin)
                    predecesseurs[voisin] = case
                    self.__current_file.enfiler(voisin)
                    self.__animation_help.append(("push", voisin))

        if trouve:
            case = sortie
            while case is not None:
                self.__result.append(case)
                case = predecesseurs[case]
            self.__result.reverse()

        self.__visited = visites

        stats["time"] = time.perf_counter() - start_time
        stats["length"] = len(self.__result)
        stats["explored"] = explored

    def a(self, stats):
        pass