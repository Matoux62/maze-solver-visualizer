def generate_maze(rows, cols):
    grid = [['.' for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        grid[i][0] = grid[i][cols - 1] = '#'
    for j in range(cols):
        grid[0][j] = grid[rows - 1][j] = '#'
    grid[1][1] = 'S'
    grid[rows - 2][cols - 2] = 'E'
    return grid