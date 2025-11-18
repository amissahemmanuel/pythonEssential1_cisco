my_list = [0,1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
to_find = 5
found = False

for i in range(len(my_list)):
    found = my_list[i] == to_find
    if found:
        break

if found:
    print("Element found at index", i)
else:
    print("absent")





# drawn = [5, 11, 9, 42, 3, 49]
# bets = [3, 7, 11, 42, 34, 49]
# hits = 0

# for number in bets:
#     if number in drawn:
#         hits += 1

# print(hits)


my_list = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]

unique_element = []

for element in my_list:
    if element not in unique_element:
        unique_element.append(element)
print("The list with unique elements only:",unique_element)
print(my_list)


my_list_1 = [1, 2, 3]
my_list_2 = []
for v in my_list_1:
    my_list_2.insert(0, v)
print(my_list_2)









