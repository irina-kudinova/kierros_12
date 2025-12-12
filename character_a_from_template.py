"""
# Ohjelmointi - character stuff printing
# Tekijä: Irina Kudinova
# Opiskelijanumero: 154058513
"""

class Character:
    """game characters with different stuff"""

    def __init__(self, name):
        """constructor"""

        self.__name = name
        self.__backpack = {}

    def give_item(self, item):
        """adding items to the character backpack
        :param item: item to add"""
        if item not in self.__backpack:
            self.__backpack[item] = 1
        else:
            self.__backpack[item] += 1


    def remove_item(self, item):
        """remove item from the character backpack
        :param item: item to remove"""
        self.__backpack[item] -= 1
        if self.__backpack[item] == 0:
            del self.__backpack[item]

    def printout(self):
        """initial print for the character and backpack"""
        print(f"Name: {self.__name}")

        if self.__backpack == {}:
            print(f"  --nothing--")
        else:
            for item in sorted(self.__backpack.keys()):
                if self.__backpack[item] == 0:
                    continue
                else:
                    print(f"  {self.__backpack[item]} {item}")

    def get_name(self):
        """return name of the character"""
        return self.__name

    def has_item(self, item):
        """check if item is in the character backpack"""
        if item in self.__backpack:
            return True
        else:
            return False

    def how_many(self, item):
        """return how many times the item is in the character backpack"""
        if item in self.__backpack:
            return self.__backpack[item]
        else:
            return 0



def main():
    character1 = Character("Conan the Barbarian")
    character2 = Character("Deadpool")

    for test_item in ["sword", "sausage", "plate armor", "sausage", "sausage"]:
        character1.give_item(test_item)

    for test_item in ["gun", "sword", "gun", "sword", "hero outfit"]:
        character2.give_item(test_item)

    character1.remove_item("sausage")
    character2.remove_item("hero outfit")

    character1.printout()
    character2.printout()

    for hero in [character1, character2]:
        print(f"{hero.get_name()}:")

        for test_item in ["sausage", "sword", "plate armor", "gun", "hero outfit"]:
            if hero.has_item(test_item):
                print(f"  {test_item}: {hero.how_many(test_item)} found.")
            else:
                print(f"  {test_item}: none found.")



if __name__ == "__main__":
    main()
