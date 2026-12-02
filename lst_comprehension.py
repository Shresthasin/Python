# lan = 'Python'
# # lst = list(lan)
# # print(lst)
# lst = [i for i in lan]
# print(type(lst))
# print(lst)
# num = [i for i in range(11)]
# print(num)
# EVEN NUMBER
# even = [i for i in range(21) if i % 2 == 0]
# print(even)
# ODD NUMBER
# odd = [i for i in range(21) if i % 2 != 0]
# print(odd)
# num = [-8, -7, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8]
# pos_even_num = [i for i in num if i % 2 == 0 and i > 0]
# print(pos_even_num)
# list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# flat_lst = [number for row in list_of_lists for number in row]
# print(flat_lst)
# LAMBA FUNCTION
# def add(a, b): return a + b


# print(add(3, 4))
# numbers = [-4, -3, -2, -1, 0, 2, 4, 6]
# fil = [i for i in numbers if i <= 0]
# print(fil)
# list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# flat = [number for row in list_of_lists for number in row]
# print(flat)
# num = [(i, 1, i, i*i, i*i*i, i*i*i*i) for i in range(10)]
# print(num)
# countries = [[('Finland', 'Helsinki')], [
#     ('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
# flat = [[lst[0].upper(), lst[0][:3], lst[1].upper()]
#         for country in countries for lst in country]
# print(flat)
# countries = [[('Finland', 'Helsinki')], [
#     ('Sweden', 'Stockholm')], [('Norway', 'Oslo')]]
# # for country in countries:
# #     for lst in country:
# #         print(f"'country' : {lst[0].upper()}, 'city' : {lst[1].upper()}")
# dic = [{'country': lst[0].upper(), 'city': lst[1].upper()}
#        for country in countries for lst in country]
# print(dic)
def slope(x1, x2, y1, y2): return (y2-y1) / (x2-x1)
def y_intercept(y1, m, x1): return y1 - m * x1


m = slope(1, 3, 2, 4)
b = y_intercept(2, m, 1)
print(m)
print(b)
