


class Animal:


    def __init__(self, name, age: int, birth_place, current_place = None):
        self.name = name
        self.age = age
        self.birth_place = birth_place
        self.current_place = current_place if current_place is not None else self.birth_place

    def change_place(self, new_place):
        if self.current_place != new_place:
            self.current_place = new_place
        else:
            print("заданы два одинаковых зоопарка")


    def get_info(self):
        print(f"Имя: {self.name}, возраст: {self.age}, место рождения: {self.birth_place}, текущее место: {self.current_place}")

    def __str__(self):
        return f"Имя: {self.name}, возраст: {self.age}, место рождения: {self.birth_place}, текущее место: {self.current_place}"

    def __repr__(self):
        return f"Имя: {self.name}"


class Lion(Animal):
    def __init__(self, name, age, birth_place, mane_color, current_place = None):
        super().__init__(name, age, birth_place, current_place)
        self.mane_color = mane_color

    def attack_hit(self):
        pass




class Parrot(Animal):

        def __init__(self, name, age, birth_place,  can_talk = False, current_place = None):
            super().__init__(name, age, birth_place, current_place)
            self.can_talk = can_talk

        def talk_lesson(self):
            self.can_talk = True
            return

        def __str__(self):
            return f"Имя: {self.name}, возраст: {self.age}, место рождения: {self.birth_place}, текущее место: {self.current_place}, умеет говорить: {self.can_talk}"



class Shark(Animal):
    pass



class Zoo:

    def __init__(self, address, animals_list = None):
        self.address = address
        self.animals_list = animals_list if animals_list is not None else []

        print(f'Адрес: {self.address}, список животных: {self.animals_list}')

    def get_info(self):
        pass

    def add_in_zoo(self, animal):
        self.animals_list.append(animal)
        animal.change_place(self.address)

    def delete_from_zoo(self, animal):
        self.animals_list.remove(animal)




Capital_Zoo = Zoo ("CA")

Lion1 = Lion("Alex", 1, "Africa", "Stipes", Capital_Zoo.address)
# Lion1.get_info()

Lion1.change_place("New_ZOO")
# Lion1.get_info()
# Capital_Zoo.get_info()
#
# Capital_Zoo.add_in_zoo(Lion1)
# Capital_Zoo.get_info()

Parrot1 = Parrot("Popka", 2, "RU")
print(Parrot1)

Parrot1.talk_lesson()
print(Parrot1)













