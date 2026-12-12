
# import requests
# from numpy.testing.print_coercion_tables import print_coercion_table
#
# URL = "https://google.com"
#
# # r = requests.get(URL)
# # print_coercion_table(r)
#
# # token = ""
# # headers_param = {}
# r = requests.get(url=URL)
# result = r.json()
#
# print(result)
# print(type(result))
# print(r.text)

import requests
# Public endpoint — no API key needed
resp = requests.get("https://api.binance.com/api/v3/ticker/price",params={"symbol": "BTCRUB"},)

content = resp.content

print(content)
print(resp.json())


# print(resp)
# → {"symbol": "BTCUSDT", "price": "84523.00"}