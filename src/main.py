"""Point d'entree du projet.

Utilisation (depuis la racine du projet) :
    python src/main.py              lance l'interface graphique
    python src/main.py gui          idem
    python src/main.py test         lance les tests des algorithmes
    python src/main.py mesures      lance les mesures experimentales DFS / BFS
"""
import argparse


def lancer_interface():
    import tkinter as tk
    from interface import App
    App(tk.Tk()).start()


def lancer_tests():
    import tests
    tests.main()


def lancer_mesures():
    import mesures
    mesures.main()


def main():
    parser = argparse.ArgumentParser(description="Generation et resolution de labyrinthes (DFS / BFS)")
    parser.add_argument("mode", nargs="?", default="gui", choices=["gui", "test", "mesures"],
                        help="gui : interface graphique (par defaut), test : tests, mesures : mesures DFS/BFS")
    args = parser.parse_args()

    if args.mode == "test":
        lancer_tests()
    elif args.mode == "mesures":
        lancer_mesures()
    else:
        lancer_interface()


if __name__ == "__main__":
    main()
