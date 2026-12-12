

import json
import yaml
import pandas as pd
import csv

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
        self.pandasframe_test = pd.DataFrame(self.dict1)

    def export_to_yaml(self, filename):
        with open(filename, 'w') as f:
            yaml.dump(self.dict1, f)

    def import_from_yaml(self, filename):
        with open(filename, 'r') as f:
            self.dict1 = yaml.load(f, Loader=yaml.FullLoader)

    def export_to_json(self, filename):
        with open(filename, "w", encoding='utf-8') as f:
            json.dump(self.dict1, f, indent=4)

    def import_from_json(self, filename):
        with open(filename, 'r') as f:
            self.dict1 = json.load(f)


    def save_to_csv(self, filename = "test.csv"):
        self.pandasframe_test.to_csv(filename, index=False)

    def from_csv_to_df(self, filename):
        self.pandasframe_test = pd.read_csv(filename)

    def show_data(self):
        print(self.dict1)

    def show_df_data(self):
        print(self.pandasframe_test)



test_dict = Dict()

# test_dict.export_to_json("test_dict2.json")

# print(test_dict.import_from_json("test_dict2.json"))


# test_dict.import_from_yaml('cars_info.yaml')




