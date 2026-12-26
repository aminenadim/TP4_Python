import math
from abc import ABC, abstractmethod


class Forme(ABC):
    @abstractmethod
    def aire(self):
        pass

    def __str__(self):
        return f"{self.__class__.__name__} – aire : {self.aire():.2f}"


class Cercle(Forme):
    def __init__(self, rayon):
        self.rayon = rayon

    def aire(self):
        return math.pi * self.rayon ** 2


class Rectangle(Forme):
    def __init__(self, largeur, hauteur):
        self.largeur = largeur
        self.hauteur = hauteur

    def aire(self):
        return self.largeur * self.hauteur


class Triangle(Forme):
    def __init__(self, base, hauteur):
        self.base = base
        self.hauteur = hauteur

    def aire(self):
        return 0.5 * self.base * self.hauteur


class Carre(Rectangle):
    """Rectangle dont les côtés restent toujours égaux."""

    def __init__(self, cote):
        super().__init__(cote, cote)

    def __setattr__(self, nom, valeur):
        if nom in ("largeur", "hauteur"):
            super().__setattr__("largeur", valeur)
            super().__setattr__("hauteur", valeur)
        else:
            super().__setattr__(nom, valeur)


class ColorMixin:
    CODES = {"rouge": "31", "vert": "32", "bleu": "34"}

    def __init__(self, *args, couleur="bleu", **kwargs):
        if couleur not in self.CODES:
            raise ValueError(f"Couleur inconnue : {couleur}")
        super().__init__(*args, **kwargs)
        self.couleur = couleur

    def __str__(self):
        return f"\033[{self.CODES[self.couleur]}m{super().__str__()}\033[0m"


class CercleColore(ColorMixin, Cercle):
    pass


if __name__ == "__main__":
    formes = [Cercle(3), Rectangle(4, 5), Triangle(6, 2)]
    for f in formes:
        print(f)

    print()
    print(Carre(4))
    print(CercleColore(2, couleur="rouge"))
