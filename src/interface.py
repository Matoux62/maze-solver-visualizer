import time
import tkinter as tk
from tkinter import ttk, messagebox
from enum import Enum, auto
from generator import generate_maze, maze_without_solution
from labyrinthe import Labyrinthe
from solver import Solver

class GenerationMethod(Enum):
    RANDOM = auto()
    MANUAL = auto()

class ResolveMethod(Enum):
    DFS = auto()
    BFS = auto()
    A_STAR = auto()

CELL_COLORS = {
    '#': "#2b3445",
    '.': "#e6e8ef",
    'S': "#3fa46a",
    'E': "#d64545",
    'push': "#8fb3e0",
    'pop': "#9aa3b5",
    'path': "#f2b134",
}

class DashBoard(ttk.Frame):
    def __init__(self, parent, on_generate, on_load_unsolvable, on_resolve, on_clear):
        super().__init__(parent, padding=10)

        self.__on_generate = on_generate
        self.__on_load_unsolvable = on_load_unsolvable
        self.__on_resolve = on_resolve
        self.__on_clear = on_clear

        self.__rows = tk.IntVar(value=20)
        self.__cols = tk.IntVar(value=20)
        self.__generation_method = tk.IntVar(value=GenerationMethod.RANDOM.value)
        self.__animate = tk.BooleanVar(value=True)
        self.__delay = tk.IntVar(value=50)
        self.__stats = {"algo": "—", "status": "—","explored": "—","length": "—","time": "—"}

        self.__resolve_buttons = []
        self.__has_maze = False

        self.__build_generation()
        self.__build_resolve()
        self.__build_animation()
        self.__build_stats()

    def is_animate(self):
        return self.__animate.get()

    def get_delay(self):
        return self.__delay.get()

    def update_stats(self, stat_name, value):
        if not self.__stats[stat_name]:
            return
        self.__stats[stat_name].set(value)

    def log(self, message):
        self.__log.configure(state="normal")
        self.__log.insert("end", f"[{time.strftime('%H:%M:%S')}] {message}\n")
        self.__log.see("end")
        self.__log.configure(state="disabled")

    def reset_stats(self):
        for var in self.__stats.values():
            var.set("—")

    def update_state(self, has_maze, resolved):
        self.__has_maze = has_maze

        for button in self.__resolve_buttons:
            self.__set_enabled(button, has_maze and not resolved)
        self.__set_enabled(self.__clear_button, has_maze and resolved)

        self.__set_enabled(self.__animate_check, has_maze)
        self.__update_delay_state()

    def __set_enabled(self, widget, enabled):
        widget.state(["!disabled"] if enabled else ["disabled"])

    def __update_delay_state(self):
        self.__set_enabled(self.__delay_scale, self.__has_maze and self.__animate.get())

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
        ttk.Button(section, text="Load maze without solution", command=self.__on_load_unsolvable).grid(row=4, column=0, columnspan=2, sticky="ew", pady=(5, 0))
        
        section.columnconfigure(1, weight=1)

    def __build_resolve(self):
            section = ttk.LabelFrame(self, text="Resolve Section", padding=10)
            section.pack(fill="x", pady=(0, 10))
    
            for method, label in [(ResolveMethod.DFS, "Resolve with DFS"),
                                  (ResolveMethod.BFS, "Resolve with BFS"),
                                  (ResolveMethod.A_STAR, "Resolve with A*")]:
                button = ttk.Button(section, text=label, command=lambda m=method: self.__on_resolve(m))
                button.pack(fill="x", pady=(0, 5))
                self.__resolve_buttons.append(button)
    
            self.__clear_button = ttk.Button(section, text="Clear", command=self.__on_clear)
            self.__clear_button.pack(fill="x")

    def __build_animation(self):
        section = ttk.LabelFrame(self, text="Animation Section", padding=10)
        section.pack(fill="x", pady=(0, 10))

        self.__animate_check = ttk.Checkbutton(section, text="Animate resolution", variable=self.__animate, command=self.__update_delay_state)
        self.__animate_check.pack(anchor="w")

        self.__delay_text = ttk.Label(section, text="Delay: 50 ms")
        self.__delay_text.pack(anchor="w", pady=(8, 0))
        self.__delay_scale = ttk.Scale(section, from_=1, to=500, variable=self.__delay, command=self.__update_delay_text)
        self.__delay_scale.pack(fill="x")

    def __update_delay_text(self, value):
        self.__delay_text.config(text=f"Delay: {float(value):.0f} ms")

    def __build_stats(self):
        section = ttk.LabelFrame(self, text="Stats Section", padding=10)
        section.pack(fill="both", expand=True)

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

    def play_step(self, step):
        action, cell = step
        if action == "push":
            self.canvas.itemconfig(self.__ids[cell[0]][cell[1]], fill=CELL_COLORS["push"])
        else:
            self.canvas.itemconfig(self.__ids[cell[0]][cell[1]], fill=CELL_COLORS["pop"])

    def draw_path(self, path):
        for i, j in path[1:-1]:
            self.canvas.itemconfig(self.__ids[i][j], fill=CELL_COLORS["path"])

    def __layout(self):
        if not self.__ids:
            return

        width = self.canvas.winfo_width()
        height = self.canvas.winfo_height()

        size = min(width / self.__cols, height / self.__rows)
        offset_x = (width - size * self.__cols) / 2
        offset_y = (height - size * self.__rows) / 2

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

        self.__maze = None
        self.__solver = None
        self.__resolved_with = None
        self.__animation_job = None

        self.__dashboard = DashBoard(self.__root, self.__generate, self.__load_unsolvable, self.__resolve, self.__clear_clicked)
        self.__view = MazeView(self.__root)

        self.__dashboard.pack(side="left", fill="y")
        self.__view.canvas.pack(side="right", fill="both", expand=True)

        self.__refresh_dashboard()

    def __refresh_dashboard(self):
        has_maze = self.__maze is not None
        resolved = self.__resolved_with is not None
        self.__dashboard.update_state(has_maze, resolved)

    def __generate(self, rows, cols, method):
        self.__clear()
        if method == GenerationMethod.RANDOM:
            maze = Labyrinthe(generate_maze(rows, cols))
            self.__set_maze(maze, f"Maze generated ({maze.get_rows()}x{maze.get_cols()})")
        elif method == GenerationMethod.MANUAL:
            pass
        self.__refresh_dashboard()

    def __load_unsolvable(self):
        self.__clear()
        self.__set_maze(Labyrinthe(maze_without_solution()), "Loaded maze without solution")
        self.__refresh_dashboard()

    def __set_maze(self, maze, message):
        self.__maze = maze
        self.__solver = Solver(self.__maze)
        self.__resolved_with = None
        self.__view.draw(self.__maze)
        self.__dashboard.log(message)

    def __resolve(self, method):
        if self.__maze is None or self.__resolved_with is not None:
            return
        algorithms = {
            ResolveMethod.DFS: ("DFS", self.__solver.dfs),
            ResolveMethod.BFS: ("BFS", self.__solver.bfs),
            ResolveMethod.A_STAR: ("A*", self.__solver.a),
        }
        name, algorithm = algorithms[method]

        self.__dashboard.update_stats("algo", name)
        self.__dashboard.update_stats("status", "Running")
        self.__dashboard.log(f"Solving with {name}...")
        self.__root.update_idletasks()

        result_from_solver = {}
        algorithm(result_from_solver)

        found = result_from_solver["found"]
        self.__dashboard.update_stats("status", "Path found" if found else "No solution")
        self.__dashboard.update_stats("time", f"{result_from_solver['time'] * 1000:.3f} ms")
        self.__dashboard.update_stats("length", f"{result_from_solver['length']} cells" if found else "—")
        self.__dashboard.update_stats("explored", f"{result_from_solver['explored']} cells")

        if found:
            self.__dashboard.log(f"{name}: path of {result_from_solver['length']} cells, "
                                 f"{result_from_solver['explored']} cells explored, "
                                 f"{result_from_solver['time'] * 1000:.3f} ms")
        else:
            self.__dashboard.log(f"{name}: no solution ({result_from_solver['explored']} cells explored)")

        self.__resolved_with = method
        self.__refresh_dashboard()

        step = self.__solver.get_animation_help()
        self.__animation_tick(step)

    def __animation_tick(self, step, index=0):
        self.__animation_job = None
        if index == len(step):
            self.__end_of_resolution()
            return

        if not self.__dashboard.is_animate():
            for s in step[index:]:
                self.__view.play_step(s)
            self.__end_of_resolution()
            return

        self.__view.play_step(step[index])
        self.__animation_job = self.__root.after(self.__dashboard.get_delay(), self.__animation_tick, step, index + 1)

    def __end_of_resolution(self):
        path = self.__solver.get_result()
        if path:
            self.__view.draw_path(path)
        else:
            messagebox.showwarning("No solution", "The exit cannot be reached from the entrance: no path exists.")

    def __clear_clicked(self):
        self.__clear()
        self.__dashboard.log("Path cleared")

    def __stop_animation(self):
        if self.__animation_job is not None:
            self.__root.after_cancel(self.__animation_job)
            self.__animation_job = None

    def __clear(self):
        self.__stop_animation()
        if self.__maze is None:
            return

        self.__dashboard.reset_stats()
        self.__solver = Solver(self.__maze)
        self.__resolved_with = None
        self.__view.draw(self.__maze)
        self.__refresh_dashboard()

    def start(self):
        self.__root.mainloop()

App(tk.Tk()).start()
