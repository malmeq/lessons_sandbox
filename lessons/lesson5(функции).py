


# def function1():
#     print('a')
#     print('b')
#
#
# # for one_element in [1, 2, 3]:
# #     function1()
#
#
# def function2(local_element):
#     print(local_element, local_element * 2)
#
# for one_element in [1, 2, 3]:
#     function2(one_element)
#
#
# def function3(name, surname:str =  "Сидоров"):
#     print(f'name is {str(name)}, surname is {str(surname)}')
#
# function3('Иван')
#
# def sum2(a, b):
#     result = a + b
#     return result
#
# print(sum2(1, 2))
#
# def func123(a:int):
#     return a * 2
#
# print(func123(3))


# def function():
#     print('a')
#
# function()


# def function1(a):
#     if a % 2 == 0:
#         print("a четное число")
#     elif a % 2 == 1:
#         print("a нечетное число")
#     else:
#         print("a равно нулю")

# function1(5)


# def func(name, surname, age:int):
#     print(f'Имя {name}, Фамилия {surname}, Возраст {age}')
#
#
#
# func("Иван","Золо", 2)
#print(func("Лили", "Тили", 123))


# def sum_func(a):
#     sum = 0
#     for i in a:
#         sum += i
#     function1(sum)
#     return sum
#
# print(sum_func([1, 2, 3]))


# def bubble_sort(arr):
#     n = len(arr)
#     for i in range(n - 1):
#         swapped = False
#         for j in range(n - 1 - i):
#             if arr[j] > arr[j + 1]:
#                 arr[j], arr[j + 1] = arr[j + 1], arr[j]
#                 swapped = True
#         if not swapped:
#             break
#     return arr
#
# print(bubble_sort([5, 4, 3, 2, 1]))












def sort_by_bubble(arr):
    len_arr = len(arr)
    for pass_idx in range(len_arr - 1):
        for pair_idx in range(len_arr-1-pass_idx):
            if arr[pair_idx] > arr[pair_idx+1]:
                arr[pair_idx], arr[pair_idx+1] = arr[pair_idx+1], arr[pair_idx]
    return arr


print(sort_by_bubble([5, 3, 8, 1]))



























