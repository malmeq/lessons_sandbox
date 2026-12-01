


ls1 = [1, 0, 1, 1, 0]
#
# def finder(arr):
#     counter = 0
#     arr_len = len(arr)
#     for checker in range(arr_len - 1):
#         if arr[checker] == 1 and arr[checker+1]:
#             counter += 1
#         # elif arr[checker] == 0:
#         #     counter -= 1
#     return counter
#
# print(finder(ls1))

#
# def max_ones_sequence(arr):
#     current_count = 0
#     max_count = 0
#
#     for num in arr:
#         if num == 1:
#             current_count += 1
#         else:
#             current_count = 0
#         max_count = max(max_count, current_count)
#
#     return max_count
#
# print(max_ones_sequence(ls1))


# a = "шалаш"
#
# b = "жопа"
#
# def analgram(word1):
#     return word1 == word1[::-1]
#
# print(analgram(a))
# print(analgram(b))


def generate_parentheses(n):
    result = []

    def backtrack(s="", open_count=0, close_count=0):
        if len(s) == 2 * n:
            result.append(s)
            return

        if open_count < n:
            backtrack(s + "(", open_count + 1, close_count)

        if close_count < open_count:
            backtrack(s + ")", open_count, close_count + 1)

    backtrack()
    return result

print(generate_parentheses(4))
