import random
from generator import generate_maze, maze_without_solution
from labyrinthe import Labyrinthe
from solver import Solver


def g(lignes):
    return [list(l) for l in lignes]


simple = g([
    "S...#",
    "###.#",
    "###.E",
])

exemple = g([
    "S.#....",
    "#.#.##.",
    "#....#.",
    "####.#.",
    ".....#.",
    ".###...",
    "...###E",
])

proches = g([
    ".....",
    ".SE..",
    ".....",
])


def resoudre(grille, algo):
    lab = Labyrinthe(grille)
    s = Solver(lab)
    stats = {}
    getattr(s, algo)(stats)
    return lab, stats, s.get_result()


def verifier_chemin(lab, chemin):
    if chemin[0] != lab.trouve_entree() or chemin[-1] != lab.trouve_sortie():
        return False
    for i, j in chemin:
        if not lab.est_valide(i, j):
            return False
    for a, b in zip(chemin, chemin[1:]):
        if abs(a[0] - b[0]) + abs(a[1] - b[1]) != 1:
            return False
    return True


def tester(nom, grille, existe=True):
    for algo in ("dfs", "bfs"):
        lab, stats, chemin = resoudre([l[:] for l in grille], algo)
        if existe:
            ok = stats["found"] and verifier_chemin(lab, chemin)
        else:
            ok = not stats["found"] and chemin == []
        print(f"{nom:28} {algo}  longueur={stats['length']:<6} explorees={stats['explored']:<7} {'OK' if ok else 'ECHEC'}")


def main():
    tester("chemin simple", simple)
    tester("dfs pas le plus court", exemple)
    tester("sortie inaccessible", maze_without_solution(), existe=False)
    tester("entree et sortie proches", proches)
    random.seed(0)
    for n in (11, 51, 101, 201):
        tester(f"genere {n}x{n}", generate_maze(n, n))


if __name__ == "__main__":
    main()
