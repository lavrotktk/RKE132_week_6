import random

shopping_list = ["cheese", "apples", "bread", "milk", "eggs", "butter"]
# print(f"We have {len(shopping_list)} items in list.")
# print(shopping_list)

# append()
# shopping_list.append("cheese")
# print(f"We have {len(shopping_list)} items in list.")
# print(shopping_list)

# extend()
# shopping_list.extend(["flour", "sugar", "baking powder"])
# print(f"We have {len(shopping_list)} items in list.")
# print(shopping_list)

#remove()
# shopping_list.remove("cheese")
# print(f"We have {len(shopping_list)} items in list.")
# print(shopping_list)

#remove() for
# for i in shopping_list.copy():
#     if i == "cheese":
#         shopping_list.remove(i)
# print(f"We have {len(shopping_list)} items in list.")
# print(shopping_list)   

# count()
# n = shopping_list.count("cheese")
# print(f"There are {n} cheese items on the list.")

#index()
# apple_index = shopping_list.index("apples")
# print(f"You can have apples at {apple_index}")
# shopping_list[apple_index] = "bananas"
# print(shopping_list)

#item in
# found = "milk" in shopping_list
# found = False
# for item in shopping_list:
#     if item == "milk":
#         found = True
#         break

# if found:
#     print("Milk is already on the list.")
# else:
#      print("There is no milk on the list.")

#sort()
# print(shopping_list)
# shopping_list.sort()
# shopping_list.sort(reverse=True)
# print(shopping_list)

#reverse()
# shopping_list.reverse()
# print(shopping_list)

#random
random_item = random.choice(shopping_list)
print(random_item)

# for item in shopping_list:
#     print(len(item))

