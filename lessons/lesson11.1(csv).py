


import pandas as pd

l_connections = [
    {
        "user_name": "etl_user",
        "password": "123",
        "host": "etl_host"

    },
    {
        "user_name": "test_user",
        "password": "321",
        "host": "etl_host"

    }

]

df1 = pd.DataFrame(l_connections)
print(df1)
print(type(df1))

df1.to_csv("test.csv", index=False)

df2 = pd.read_csv("test.csv")

print(df2)
print(type(df2))

