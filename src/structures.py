class Pile:
    """Pile LIFO implementee par une liste Python.

    Le sommet est la fin de la liste : append et pop en fin de liste
    sont en O(1), donc empiler et depiler aussi.
    """

    def __init__(self):
        self.__elements = []

    def est_vide(self):
        return len(self.__elements) == 0

    def empiler(self, x):
        self.__elements.append(x)

    def depiler(self):
        if self.est_vide():
            raise IndexError("depiler sur une pile vide")
        return self.__elements.pop()

    def sommet(self):
        if self.est_vide():
            raise IndexError("sommet d'une pile vide")
        return self.__elements[-1]

    def format_tab(self):
        """Copie du contenu, de la base vers le sommet."""
        return list(self.__elements)


class Maillon:
    """Element d'une liste chainee : une valeur et le maillon suivant."""

    def __init__(self, val, suiv=None):
        self.val = val
        self.suiv = suiv


class File:
    """File FIFO implementee par une liste chainee.

    On garde un pointeur sur la tete (premier element, celui qu'on retire)
    et sur la queue (dernier element, apres lequel on ajoute) :
    enfiler et defiler sont donc en O(1), contrairement a list.pop(0)
    qui decale tous les elements (O(n)).
    """

    def __init__(self):
        self.__tete = None
        self.__queue = None

    def est_vide(self):
        return self.__tete is None

    def enfiler(self, x):
        maillon = Maillon(x)
        if self.est_vide():
            self.__tete = maillon
        else:
            self.__queue.suiv = maillon
        self.__queue = maillon

    def defiler(self):
        if self.est_vide():
            raise IndexError("defiler sur une file vide")
        maillon = self.__tete
        self.__tete = maillon.suiv
        if self.__tete is None:
            self.__queue = None
        return maillon.val

    def sommet(self):
        if self.est_vide():
            raise IndexError("sommet d'une file vide")
        return self.__tete.val
