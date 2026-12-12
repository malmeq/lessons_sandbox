import json
import yaml
import pandas as pd
from lessons import lesson11_2 as l

test_dict = l.Dict()

#test_dict.export_to_yaml("cars.yaml")
#test_dict.export_to_json("cars.json")

test_dict.show_data()

test_dict.import_from_yaml("cars.yaml")
test_dict.export_to_json("cars.json")

test_dict.show_data()

test_dict.import_from_json("cars.json")
test_dict.export_to_yaml("cars.yaml")

test_dict.show_data()






