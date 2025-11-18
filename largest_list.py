my_list1 = [17, 3, 11, 5, 1, 9, 7, 15, 13]
largest = my_list1[0]

for i in range(1, len(my_list1)):
    if my_list1[i] > largest:
        largest = my_list1[i]

print(f"The largest is {largest}")




#Another way to find the largest number
my_list2 = [2,6,9,0,17,54,1,22]
largest = my_list2[0]

for i in my_list2:
    if i > largest:
        largest = i

print(f"The largest is {largest}")

#Taking user input to find the largest

user_input = input("Enter your list of integers separated by comma(,)\n>>>")

my_list3 = [int(x) for x in user_input.split(",")]
print(f"My List: {my_list3}")

largest = my_list3[0]

for j in my_list3:
    if j > largest:
        largest = j

print(f"The largest is {largest}")