class Pile:
    def __init__(self):
        self.__elements = []
        self.length = len(self.__elements)

    def est_vide(self):
        return len(self.__elements) == 0

    def empiler(self, x):
        self.__elements.append(x)
        self.length = len(self.__elements)

    def depiler(self):
        x = self.__elements.pop()
        self.length = len(self.__elements)
        return x

    def sommet(self):
        return self.__elements[-1]

    def format_tab(self):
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
