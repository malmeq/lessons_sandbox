

class Car:
    def __init__(self, make, model, year, location, clear:bool = False, car_type = None, horsepower = 0):
        self.make = make
        self.model = model
        self.year = year
        self.clear = clear
        self.car_type = car_type
        self.horsepower = horsepower
        self.location = location

    def car_wash(self):
        self.clear = True

    def car_upgrade(self):
        if self.horsepower > 0:
            self.horsepower = self.horsepower * 2
        else:
            print("Базовая мощность машины не была указана")

    def change_location(self, new_location):
        self.location = new_location

    def get_info(self):
        print(f'make: {self.make}, model: {self.model}, year: {self.year}, clear: {self.clear}, location: {self.location}')

    def __str__(self):
        state_car = "чистая" if self.clear else "грязная"
        return f"{self.make}, {self.model}, {self.year}, {state_car}, {self.car_type}, {self.horsepower}, {self.location}"

    def __repr__(self):
        return self.__str__()


class SportCar(Car):
    def __init__(self, make, model, year, location, clear:bool, car_type = "Sport", horsepower = 0):
        super().__init__(make, model, year, location, clear, car_type, horsepower)


Lada = Car("AVTOVAZ", "vesta", 2020, "Russia", horsepower= 100)
Lada.car_upgrade()


Camaro = SportCar("Camaro", "USA", 2000, "France", False)
Haval = Car("China", "H6", 2022, "Rostov-on-Don" ,False, car_type = "Parketnik", horsepower= 100)

class AutoShop:
    def __init__(self, shop_name, shop_location):
        self.shop_name = shop_name
        self.shop_location = shop_location
        self.cars = []

    def add_car(self, car):
        car.change_location(self.shop_location)
        self.cars.append(car)


    def buy_car(self, car, garage):
        if car in self.cars:
            self.cars.remove(car)
            garage.accept_car(car)
        else:
            print(f"{car.model} нет в списке")

    def show_cars(self):
        print(f"Автосалон {self.shop_name}")
        for car in self.cars:
            print(f"  - {car}")



class Garage:
    def __init__(self, location):
        self.location = location
        self.cars_list = []

    def __str__(self):
        return f"{self.location}, {self.cars_list}"

    def accept_car(self, car):
        if car in self.cars_list:
            print(f"{car} уже в гараже")
            return
        car.change_location(self.location)
        self.cars_list.append(car)

My_garage = Garage("Moskow")
My_shop = AutoShop("My_Shop", "Angola")


My_shop.add_car(Lada)
My_shop.buy_car(Lada, My_garage)

My_shop.buy_car(Lada, My_garage)





# class Boat:
#     def __init__(self, make, name, year, clear:bool):
#         self.make = make
#         self.name = name
#         self.year = year
#         self.clear = clear

    # def __str__(self):
    #     return f"{self.make}, {self.name}, {self.year}, {self.clear}, "


