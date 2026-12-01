
import datetime

class Human:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def get_info(self):
        return f"Имя: {self.name}, возраст: {self.age}"


class Rota:

    def __init__(self, human_list = None):
        self.human_list = human_list if human_list is not None else []

    def add_human(self, human):
        self.human_list.append(human)

    def rem_human(self, humans: list):
        for x_human in self.human_list:
            self.human_list.remove(x_human)

    def get_rota_info(self):
        for x_human in self.human_list:
            print(x_human.get_info())



class Polk:

    def __init__(self, rota_list = None):
        self.rota_list = rota_list if rota_list is not None else []

    def add_rota(self, rota):
        self.rota_list.append(rota)

    def rem_human(self, humans: list):
        for x_rota in self.rota_list:
            x_rota.rem_human(humans)

    def get_polk_info(self):
        for x_rota in self.rota_list:
            for x_human in x_rota.human_list:
                print(x_human.get_info())




