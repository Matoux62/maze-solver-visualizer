from enum import Enum, auto
from structures import *
import time

class Solver:

    def __init__(self, labyrinthe):
        self.__labyrinthe = labyrinthe

        self.__current_pile = Pile()
        self.__current_file = File()
        self.__animation_help = []
        self.__visited = set()
        self.__result = []

    def get_animation_help(self):
        return self.__animation_help

    def get_result(self):
        return self.__result

    def reset(self):
        self.__current_pile = Pile()
        self.__current_file = File()
        self.__visited = set()
        self.__animation_help = []
        self.__result = []

    def dfs(self, stats):
        """Parcours en profondeur avec une pile.

        La pile ne contient qu'un seul voisin empile a la fois : elle represente
        donc toujours le chemin courant de l'entree jusqu'a la case au sommet.
        Quand la sortie est atteinte, le contenu de la pile EST le chemin.

        Remplit `stats` avec :
          - found    : True si la sortie est accessible, False sinon
          - length   : nombre de cases du chemin (0 si aucun chemin)
          - explored : nombre de cases distinctes visitees
          - time     : temps d'execution en secondes
        """
        start_time = time.perf_counter()
        entree = self.__labyrinthe.trouve_entree()
        sortie = self.__labyrinthe.trouve_sortie()

        # set : test d'appartenance en O(1) en moyenne (une liste serait en O(V))
        self.__visited = {entree}
        self.__current_pile.empiler(entree)
        trouve = False

        while not self.__current_pile.est_vide():
            case = self.__current_pile.sommet()

            if case == sortie:
                trouve = True
                if self.__animation_help:
                    self.__animation_help.pop()
                break

            avance = False
            for voisin in self.__labyrinthe.voisins(case[0], case[1]):
                if voisin not in self.__visited:
                    self.__visited.add(voisin)
                    self.__current_pile.empiler(voisin)
                    self.__animation_help.append(("push", voisin))
                    avance = True
                    break

            if not avance:
                case = self.__current_pile.depiler()
                self.__animation_help.append(("pop", case))

        self.__result = self.__current_pile.format_tab() if trouve else []

        stats["time"] = time.perf_counter() - start_time
        stats["found"] = trouve
        stats["length"] = len(self.__result)
        stats["explored"] = len(self.__visited)

    def bfs(self, stats):
        """Parcours en largeur avec une file (FIFO).

        Les cases sont traitees par distance croissante depuis l'entree, donc
        le premier chemin trouve vers la sortie est un plus court chemin.
        Le predecesseur de chaque case decouverte est memorise pour pouvoir
        reconstruire le chemin en remontant depuis la sortie.

        Remplit `stats` avec :
          - found    : True si la sortie est accessible, False sinon
          - length   : nombre de cases du chemin (0 si aucun chemin)
          - explored : nombre de cases retirees de la file (traitees)
          - time     : temps d'execution en secondes
        """
        start_time = time.perf_counter()
        explored = 0
        entree = self.__labyrinthe.trouve_entree()
        sortie = self.__labyrinthe.trouve_sortie()

        # set : test d'appartenance en O(1) en moyenne (une liste serait en O(V))
        visites = {entree}
        predecesseurs = {entree: None}
        trouve = False

        self.__current_file.enfiler(entree)

        while not self.__current_file.est_vide():
            case = self.__current_file.defiler()
            explored += 1

            if case == sortie:
                trouve = True
                break

            for voisin in self.__labyrinthe.voisins(case[0], case[1]):
                if voisin not in visites:
                    visites.add(voisin)
                    predecesseurs[voisin] = case
                    self.__current_file.enfiler(voisin)
                    if voisin != sortie:
                        self.__animation_help.append(("push", voisin))

        if trouve:
            case = sortie
            while case is not None:
                self.__result.append(case)
                case = predecesseurs[case]
            self.__result.reverse()

        self.__visited = visites

        stats["time"] = time.perf_counter() - start_time
        stats["found"] = trouve
        stats["length"] = len(self.__result)
        stats["explored"] = explored

    def a(self, stats):
        pass