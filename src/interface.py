import tkinter as tk
from tkinter import ttk
from enum import Enum, auto
from generator import generate_maze
from labyrinthe import Labyrinthe
from solver import Solver

class GenerationMethod(Enum):
    RANDOM = auto()
    MANUAL = auto()

class ResolveMethod(Enum):
    DFS = auto()
    BFS = auto()
    C_STAR = auto()

CELL_COLORS = {
    '#': "#2b3445",
    '.': "#e6e8ef",
    'S': "#3fa46a",
    'E': "#d64545",
}

class DashBoard(ttk.Frame):
    def __init__(self, parent, on_generate, on_resolve, on_clear):
        super().__init__(parent, padding=10)

        self.__on_generate = on_generate
        self.__on_resolve = on_resolve
        self.__on_clear = on_clear

        self.__rows = tk.IntVar(value=20)
        self.__cols = tk.IntVar(value=20)
        self.__generation_method = tk.IntVar(value=GenerationMethod.RANDOM.value)

        self.__build_generation()
        self.__build_resolve()
        self.__build_animation()
        self.__build_stats()

    def hide_resolve_method(self, hide):
        if hide:
            self.__button_resolve_dfs.state(["disabled"])
            self.__button_resolve_bfs.state(["disabled"])
            self.__button_resolve_a_star.state(["disabled"])
        else:
            self.__button_resolve_dfs.state(["!disabled"])
            self.__button_resolve_bfs.state(["!disabled"])
            self.__button_resolve_a_star.state(["!disabled"])

    def __generate_clicked(self):
        self.__on_generate(self.__rows.get(), self.__cols.get(), GenerationMethod(self.__generation_method.get()))

    def __build_generation(self):
        section = ttk.LabelFrame(self, text="Generation Section", padding=10)
        section.pack(fill="x", pady=(0, 10))

        ttk.Label(section, text="Rows").grid(row=0, column=0, sticky="w")
        ttk.Spinbox(section, from_=5, to=201, increment=2, width=6, textvariable=self.__rows).grid(row=0, column=1, sticky="e", pady=2)
        ttk.Label(section, text="Columns").grid(row=1, column=0, sticky="w")
        ttk.Spinbox(section, from_=5, to=201, increment=2, width=6, textvariable=self.__cols).grid(row=1, column=1, sticky="e", pady=2)

        ttk.Radiobutton(section, text="Random", value=GenerationMethod.RANDOM.value, variable=self.__generation_method).grid(row=2, column=0, sticky="w", pady=(8, 0))
        ttk.Radiobutton(section, text="Manual", value=GenerationMethod.MANUAL.value, variable=self.__generation_method).grid(row=2, column=1, sticky="w", pady=(8, 0))

        ttk.Button(section, text="Generate", command=self.__generate_clicked).grid(row=3, column=0, columnspan=2, sticky="ew", pady=(8, 0))
        
        section.columnconfigure(1, weight=1)

    def __build_resolve(self):
        section = ttk.LabelFrame(self, text="Resolve Section", padding=10)
        section.pack(fill="x", pady=(0, 10))

        self.__button_resolve_dfs = ttk.Button(section, text="Resolve with DFS", command=lambda: self.__on_resolve(ResolveMethod.DFS))
        self.__button_resolve_dfs.pack(fill="x")
        self.__button_resolve_bfs = ttk.Button(section, text="Resolve with BFS", command=lambda: self.__on_resolve(ResolveMethod.BFS))
        self.__button_resolve_bfs.pack(fill="x", pady=5)
        self.__button_resolve_a_star = ttk.Button(section, text="Resolve with A*", command=lambda: self.__on_resolve(ResolveMethod.C_STAR))
        self.__button_resolve_a_star.pack(fill="x")
        ttk.Button(section, text="Clear", command=self.__on_clear).pack(fill="x", pady=(5, 0))

    def __build_animation(self):
        section = ttk.LabelFrame(self, text="Animation Section", padding=10)
        section.pack(fill="x", pady=(0, 10))

        self.__animate = tk.BooleanVar(value=True)
        ttk.Checkbutton(section, text="Animate resolution", variable=self.__animate)    .pack(anchor="w")

        self.__delay = tk.IntVar(value=50)
        self.__delay_text = ttk.Label(section, text="Delay: 50 ms")
        self.__delay_text.pack(anchor="w", pady=(8, 0))
        ttk.Scale(section, from_=1, to=500, variable=self.__delay, command=self.__update_delay_text).pack(fill="x")

    def __update_delay_text(self, value):
        self.__delay_text.config(text=f"Delay: {float(value):.0f} ms")

    def __build_stats(self):
        section = ttk.LabelFrame(self, text="Stats Section", padding=10)
        section.pack(fill="both", expand=True)

        self.__stats = {}
        for i, (key, label) in enumerate([("algo", "Algorithm"),("status", "Status"),("explored", "Explored cells"),("length", "Path length"),("time", "Time"),]):
            self.__stats[key] = tk.StringVar(value="—")
            ttk.Label(section, text=label).grid(row=i, column=0, sticky="w", pady=1)
            ttk.Label(section, textvariable=self.__stats[key]).grid(row=i, column=1, sticky="e", pady=1)

        ttk.Label(section, text="Log").grid(row=5, column=0, sticky="w", pady=(10, 2))
        self.__log = tk.Text(section, height=8, width=30, state="disabled", wrap="word")
        self.__log.grid(row=6, column=0, columnspan=2, sticky="nsew")

        section.columnconfigure(1, weight=1)
        section.rowconfigure(6, weight=1)
    
class MazeView:
    def __init__(self, parent):
        self.canvas = tk.Canvas(parent)
        self.__ids = []
        self.__rows = 0
        self.__cols = 0
        self.canvas.bind("<Configure>", lambda event: self.__layout())

    def draw(self, maze):
        self.canvas.delete("all")
        self.__rows = maze.get_rows()
        self.__cols = maze.get_cols()
        self.__ids = []

        for i in range(self.__rows):
            row_ids = []
            for j in range(self.__cols):
                rect = self.canvas.create_rectangle(
                    0, 0, 0, 0, fill=CELL_COLORS[maze.get_cell(i, j)], width=0)
                row_ids.append(rect)
            self.__ids.append(row_ids)

        self.__layout()

    def __layout(self):
        if not self.__ids:
            return

        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()

        size = min(width // self.__cols, height // self.__rows)
        offset_x = (width - size * self.__cols) // 2
        offset_y = (height - size * self.__rows) // 2

        for i in range(self.__rows):
            for j in range(self.__cols):
                x0 = offset_x + j * size
                y0 = offset_y + i * size
                self.canvas.coords(self.__ids[i][j], x0, y0, x0 + size, y0 + size)

class App:

    def __init__(self, root):
        self.__root = root
        self.__root.title("Maze Solver Visualizer")
        self.__root.geometry("1200x800")

        self.__dashboard = DashBoard(self.__root, self.__generate, self.__resolve, self.__clear)
        self.__view = MazeView(self.__root)

        self.__dashboard.pack(side="left", fill="y")
        self.__view.canvas.pack(side="right", fill="both", expand=True)

        self.__solver = None
        self.__maze = None

    def __generate(self, rows, cols, method):
        if method == GenerationMethod.RANDOM:
            if self.__solver:
                self.__clear()
            self.__maze = Labyrinthe(generate_maze(rows, cols))
            self.__solver = Solver(self.__maze)
            self.__view.draw(self.__maze)
        elif method == GenerationMethod.MANUAL:
            pass

    def __resolve(self, method):
        if method == ResolveMethod.DFS:
            self.__solver.dfs()
        elif method == ResolveMethod.BFS:
            self.__solver.bfs()
        elif method == ResolveMethod.C_STAR:
            self.__solver.a()
        self.__dashboard.hide_resolve_method(True)

    def __clear(self):
        self.__solver.reset()
        self.__dashboard.hide_resolve_method(False)

    def start(self):
        self.__root.mainloop()

App(tk.Tk()).start()
