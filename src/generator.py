import random
from structures import Pile

def get_possible_next(grid, coord):
    rows, cols = len(grid), len(grid[0])
    next = []
    for direction in [(-2, 0), (2, 0), (0, -2), (0, 2)]:
        destination = (coord[0]+direction[0], coord[1]+direction[1])
        if 1 <= destination[0] <= (rows-2) and 1 <= destination[1] <= (cols-2) and grid[destination[0]][destination[1]] == '#':
            next.append(destination)
    return next


def generate_maze(rows, cols):
    if rows % 2 == 0:
        rows += 1
    if cols % 2 == 0:
        cols += 1

    grid = [['#' for _ in range(cols)] for _ in range(rows)]
    grid[1][1] = '.'

    pile = Pile()
    pile.empiler((1, 1))

    while not pile.est_vide():
        current = pile.sommet()
        possible_next = get_possible_next(grid, current)

        if possible_next:
            next = random.choice(possible_next)
            grid[(next[0] + current[0])//2][(next[1] + current[1])//2] = '.'
            grid[next[0]][next[1]] = '.'
            pile.empiler(next)
        else:
            pile.depiler()

    grid[1][1] = 'S'
    grid[rows - 2][cols - 2] = 'E'
    return grid

# Labyrinthe predefini sans solution : la sortie E est entouree de murs.
# Sert a montrer le cas "aucune solution" (le generateur produit toujours
# des labyrinthes resolubles).
LABYRINTHE_SANS_SOLUTION = [
    "###########",
    "#S..#.....#",
    "###.#.###.#",
    "#...#...#.#",
    "#.#####.#.#",
    "#.....#.#.#",
    "#####.#.###",
    "#.....#.#E#",
    "#.#####.###",
    "#.......#.#",
    "###########",
]


def maze_without_solution():
    # Nouvelle copie a chaque appel, au format liste de listes
    return [list(ligne) for ligne in LABYRINTHE_SANS_SOLUTION]
