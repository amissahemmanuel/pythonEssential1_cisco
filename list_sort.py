# my_list = [8, 10, 6, 2, 4]  # list to sort
# swapped = True  # It's a little fake, we need it to enter the while loop.

# while swapped:
#     swapped = False  # no swaps so far
#     for i in range(len(my_list) - 1):
#         if my_list[i] > my_list[i + 1]:
#             swapped = True  # a swap occurred!
#             my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i]

# print(my_list)


print("\nThis program take in user input list and sort them in ascending oder")

user_input = input("Enter your integer list separated by comma(,):\n>>>")
my_list = [int(x) for x in user_input.split(",")]

swapped = True
while swapped:
    swapped = False
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i+1]:
            swapped = True
            my_list[i], my_list[i+1] = my_list[i+1], my_list[i]

print(f"Sorted List: {my_list}")