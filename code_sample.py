# list = [1,1,2,2,2,3,3,3,"pl","pl","pl","pl"]
# sayac = {}
#
# for i in list:
#     sayac[i] = sayac.get(i,0)+1
#
# max(sayac, key=sayac.get)
from collections import defaultdict

# x = 121
# if x < 0:
#     print(False)
#
# str_x = str(x)
# for i in range(int(len(str_x) / 2)):
#     print(str_x[-(i + 1)])
#     print(str_x[i])
#     if str_x[i] != str_x[-(i + 1)]:
#
#         print(True)
# def char_counter(_input):
#     _input = _input.replace(" ", "")
#     counter = {}
#
#     for i in range(len(_input)):
#         counter[_input[i]] = counter.get(_input[i],0)+1
#     return counter
# print(char_counter("hello world"))
#
# girdi  = [1, 3, 2, 3, 4, 1, 5]
#
# def unique_list(elements):
#     counter = {}
#     for i in elements:
#         counter[i] = counter.get(i, 0)
#     return list(counter.keys())
#
# unique_list(girdi)
#
# list1 = [1, 2, 3, 4, 5]
# list2 = [3, 4, 5, 6, 7]
#
# def get_intersection(liste1,liste2):
#     liste1 = set(liste1)
#     liste2 = set(liste2)
#
#     return liste1.intersection(liste2)
#
# get_intersection(list1, list2)

girdi1 = "({[]})"   # True
girdi2 = "({[})"    # False
girdi3 = "((("      # False

girdi  = ["elma", "armut", "erik", "ayva", "beyin"]
çıktı  = {"e": ["elma", "erik"], "a": ["armut", "ayva"], "b": ["beyin"]}

def gropby_first_char(data):
    new_dict = defaultdict(list)
    for element in data:
        new_dict[element[0]].append(element)
    return new_dict

print(gropby_first_char(girdi))

dict1_ = {"a": 1, "b": 2, "c": 3}
dict2_ = {"b": 4, "c": 1, "d": 5}

def merge_dicts(dict1, dict2):
    for key, value in dict2.items():
        try:
            dict1[key] += value
        except KeyError:
          dict1[key] = value
    return dict1

print(merge_dicts(dict1_, dict2_))



