


class Human:
    _name: str
    _location: str

    def __init__(self, name = "Ivan"):
        self._name = name
        self._location = "Moskow"

    def get_location(self):
        return self._name + ": " + self._location

    def set_location(self, location):
        self._location = location

    def get_age(self):
        return self._name

class Children(Human):
    _age = 5

    def __init__(self, name):
        super().__init__(name)

    def set_age(self, age):
        self._age = age

    def get_age(self):
        return self._name + ": " + str(self._age)


class Bus:
    __children: list()

    def __init__(self, children):
        self.__children = children

    def add_children(self, children: list):
        self.__children = self.__children + children

    def remove_children(self, children: list):
        for one_child in children:
            if one_child in self.__children:
                self.__children.remove(one_child)

    def print_all_children_locations(self):
        for one_child in self.__children:
            print(one_child.get_location())

    def go_to_new_location(self, new_location):
        for one_child in self.__children:
            one_child.set_location(new_location)



one_human = Human("Ivan")
print(one_human.get_location())


first_child = Children("Jopov")
second_child = Children("Popov")
third_child = Children("Huev")


one_bus = Bus([first_child, second_child])
one_bus.print_all_children_locations()

print("_____________________________________")
one_bus.add_children([third_child])

one_bus.print_all_children_locations()

print("_____________________________________")
one_bus.remove_children([first_child, second_child])

one_bus.go_to_new_location("Cyprus")
one_bus.print_all_children_locations()



##################################################################################################################

list1 = [1, 2 ,3 ,4 ,5, "Hi", 6 ,7 ,8]

def list_devision(local_list):
    result = list()
    for one_item in local_list:
        try:
            result.append(one_item / 2)
        except Exception as e:
            print(e)
        finally:
            print(one_item)
    return result

print(list_devision(list1))






