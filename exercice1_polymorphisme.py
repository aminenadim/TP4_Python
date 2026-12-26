class Animal:
    def parler(self):
        raise NotImplementedError("Cette méthode doit être redéfinie")


class Chien(Animal):
    def parler(self):
        return "Ouaf !"


class Chat(Animal):
    def parler(self):
        return "Miaou !"


class Vache(Animal):
    def parler(self):
        return "Meuh !"


class Robot:
    """N'hérite pas d'Animal : illustre le duck typing."""

    def parler(self):
        return "Bip bip !"


def faire_parler(animal):
    print(animal.parler())


if __name__ == "__main__":
    animaux = [Chien(), Chat(), Chien()]
    for a in animaux:
        faire_parler(a)

    print("\nAvec la vache et le robot :")
    collection = [Chien(), Chat(), Vache(), Robot()]
    for element in collection:
        faire_parler(element)

    print("\nRobot est un Animal ?", isinstance(Robot(), Animal))
