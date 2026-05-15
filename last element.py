
user_list = []


num_elements = int(input("Enter the number of elements: "))
for i in range(1,num_elements+1):
    element = input(f"Enter element {i}: ").format(i+1)
    user_list.append(element)

if user_list:
    print("First element:", user_list[0])
    print("Last element:", user_list[-1])
else:
    print("List is empty.")