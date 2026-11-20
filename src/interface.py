import tkinter as tk
from tkinter import ttk
from enum import Enum, auto

class GenerationMethod(Enum):
    RANDOM = auto()
    MANUAL = auto()

class DashBoard(ttk.Frame):
    def __init__(self, parent, on_generate):
        super().__init__(parent, padding=10)

        self.__on_generate = on_generate

        self.__rows = tk.IntVar(value=20)
        self.__cols = tk.IntVar(value=20)
        self.__generation_method = tk.IntVar(value=GenerationMethod.RANDOM.value)

        self.__build_generation()
        self.__build_resolve()
        self.__build_animation()
        self.__build_stats()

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

        ttk.Button(section, text="Resolve with DFS").pack(fill="x")
        ttk.Button(section, text="Resolve with BFS").pack(fill="x", pady=5)
        ttk.Button(section, text="Resolve with A*").pack(fill="x")
        ttk.Button(section, text="Clear").pack(fill="x", pady=(5, 0))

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
    
class LabyrintheView:
    def __init__(self, parent):
        self.canvas = tk.Canvas(parent, highlightthickness=0)

class App:

    def __init__(self, root):
        self.__root = root
        self.__root.title("Maze Solver Visualizer")
        self.__root.geometry("1200x800")

        self.__dashboard = DashBoard(self.__root, self.__generate)
        self.__view = LabyrintheView(self.__root)

        self.__dashboard.pack(side="left", fill="y")
        self.__view.canvas.pack(side="right", fill="both", expand=True)

        self.__maze = None

    def __generate(self, row, cols, method):
        if method == GenerationMethod.RANDOM:
            pass
        elif method == GenerationMethod.MANUAL:
            pass

    def start(self):
        self.__root.mainloop()

App(tk.Tk()).start()
