
import yaml
import json

l_connections = [
    {
        "user_name": "etl_user",
        "password": "123"

    },
    {
        "user_name": "test_user",
        "password": "321"

    }

]

with open(r'connections.yaml', "w") as file:
    yaml.dump(l_connections, file)

with open(r'connections.yaml', "r") as file:
    connections = yaml.load(file, Loader=yaml.FullLoader)
    print(connections)
    print(type(connections))


