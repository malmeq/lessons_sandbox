
import yaml

class Dict:

    def __init__(self):
        self.dict1 = [
            {
            "car_type": "sedan",
            "car_color": "red",
            "car_power": 100
            },

            {
            "car_type": "sedan",
            "car_color": "red",
            "car_power": 100
            }
    ]

    def import_to_yaml(self, filename):
        with open(filename, 'w') as f:
            yaml.dump(self.dict1, f)

    def export_from_yaml(self, filename):
        with open(filename, 'r') as f:
            cars = yaml.load(f, Loader=yaml.FullLoader)
            print(cars)

test_dict = Dict()

# test_dict.import_to_yaml("cars_info.yaml")

test_dict.export_from_yaml('cars_info.yaml')



