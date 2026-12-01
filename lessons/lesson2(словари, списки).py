# # list1 = [1, 2, 4444, 'mimimi']
# #
# # list2 = [1, 1, 2, 2, 3, 4]
# #
# #
# # list2 = list(set(list2))
# #
# #
# # #print(list1)
# #
# # dict1 = {'a': 1, 'b': 2, 'c': 3, 'd': 4}
# # #print(dict1['a'])
# #
# # d1 = dict()
# #
# # d1[1] = 1
# # d1['boby'] = "centr"
# #
# # #print(d1)
# #
# # #print(d1['boby'])
# #
# #
# # l2 = list()
# # l2 = [1, 2, 3, 4, 5]
# #
# # d2 = {
# #     'bob': 1,
# #     'john': 2,
# #     'john2': 3,
# #     'john3': 4,
# #     2: "jopov",
# #     "keisy": 3
# # }
# #
# #
# # print(d2.keys())
# #
# #
# # d3 = dict()
# # d3['new'] = d2
# # d3['old'] = None
# # print(d3)
# #
# # print(d3.get('new').get(2))
#
# list1 = [1, 2, 2, 3, 4, 4, 5]
# list2 = ['Charlie', 'Rickhey', 'Rickhey', 'Martin']
# list3 = [True, False, True, False]
#
# list_all = list1 + list2 + list3
#
#
# dict1 = dict()
# list_unique = list(set(list_all))
#
# dict1["unique"] = list_unique
# #print(dict)
#
# dict2 = {
#     'int': 2,
#     'boolean': True,
#     'string': 'Hello',
#     'list': list_all,
#     'tuple': (1, 2, 3),
#     'dict_test': dict1
# }
#
# #print(dict2.get('dict_test').get("unique"))
# keys = list(dict2.keys())
# values = list(dict2.values())
#
# # print(type(keys))
# # print(keys)
# # print(type(values))
# # print(values)
#
# ll1 = [1, 2, 3]
# ll2 = ["a", "b", "b"]
# ll3 = ll2 + ll1
#


# list1 = [1, 2, 3, 4, 5, 1, 2, 3, 4, 5]
# list2 = [6, 7, 8, 9, 10]
# list3 = ['gogi', 'koki', 'kaki']
#
# list_all = list(set(list1 + list2 + list3))
# print(list_all)
#
# dict_lists = dict()
#
# dict_lists['uniq'] = list_all
# print(dict_lists)
#
# dict_base = {
#     'int': 1,
#     'float': 1.2,
#     'str': 'hello',
#     'tuple': (1, 2, 3)
# }
#
# dict_dicts = {
#     "dict1": dict_lists,
#     "dict2": dict_base
# }
#
# print(dict_dicts.get("dict1").get("uniq"))
#
# list_keys = list(dict_dicts.keys())
# list_values = list(dict_dicts.values())
#
# print(list_keys)
# print(list_values)
#
# dict_base["tuple"] = (500, 100)
# print(dict_base)
#
# dict_base.pop("tuple")
# print(dict_base)


l1 = [1, 2, 3]
l2 = [1, 2, 3]
l3 = ["kiki", "kiki", "kiki", "kiki"]

l_all = list(set(l1 + l2 + l3))
#print(l_all)

dict_base = {
    "int": 11,
    "float": 12.34,
    "str": "klaus",
    "tuple": (500, 500, 123123123123)
}

dict_lists = {
    "l1": l1,
    "l2": l2,
    "l3": l3,
    "l_all": l_all
}

dict_dicts = {
    "dict_base": dict_base,
    "dict_lists": dict_lists
}

# print(dict_base.get("tuple"))
# print(dict_dicts.get("dict_lists").get("l3"))
# print(dict_dicts.get("dict_lists").get("l_all"))

dict_new = {
    "test": 2
}

dict_dicts["dict_new"] = dict_new
# print(dict_dicts)

kyes_list = list(dict_dicts.keys())
kyes_values = list(dict_dicts.values())

# print(kyes_list)
# print(kyes_values)

dict_dicts["dict_new"] = "dict_dicts"
print(dict_dicts)





