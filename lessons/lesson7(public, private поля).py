
#public
#protected
#private

class Human:
    name: str
    __age: int

    def __init__(self, v_name = "Vasua"):
        self.name = v_name
        self._password = "12345"
        self.__age = 30

    def get_age(self):
        return self.__age

    def set_age(self, v_age: int):
        if type(v_age) == int:
            self.__age = v_age




o_vasua = Human()
print(o_vasua.name)
# print(o_vasua.age)
print(o_vasua.get_age())

o_vasua.set_age(15)
print(o_vasua.get_age())