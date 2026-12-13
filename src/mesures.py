import random
from generator import generate_maze
from labyrinthe import Labyrinthe
from solver import Solver

TAILLES = (21, 51, 101, 201, 301)
NB_LABYRINTHES = 5
REPETITIONS = 10


def main():
    random.seed(42)
    print("taille    algo  temps_ms  explorees  longueur")
    for n in TAILLES:
        labs = [Labyrinthe(generate_maze(n, n)) for _ in range(NB_LABYRINTHES)]
        for algo in ("dfs", "bfs"):
            temps, explorees, longueur = 0, 0, 0
            for lab in labs:
                for _ in range(REPETITIONS):
                    s = Solver(lab)
                    stats = {}
                    getattr(s, algo)(stats)
                    temps += stats["time"]
                explorees += stats["explored"]
                longueur += stats["length"]
            temps_ms = temps / (NB_LABYRINTHES * REPETITIONS) * 1000
            print(f"{str(n) + 'x' + str(n):<9} {algo}{temps_ms:8.3f}  {explorees / NB_LABYRINTHES:9.1f}  {longueur / NB_LABYRINTHES:8.1f}")


if __name__ == "__main__":
    main()
