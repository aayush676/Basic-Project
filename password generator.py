import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
           'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
special_characters = ['!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.',
                      '/', ':', ';', '<', '=', '>', '?', '@', '[', '\\', ']', '^', '_', '`',
                      '{', '|', '}', '~']
print("Welcome to the Py_password generator")
nr_letters=int(input("how many letters would like in your password: \n"))
nr_numbers=int(input("how many symbols would like in your password: \n"))
nr_special_characters=int(input("how many special characters would like in your password: \n"))

password_list=[]
for char in range(0,nr_letters):
    password_list+=random.choice(letters)

for char in range(0,nr_special_characters):
    password_list+=random.choice(special_characters)

for char in range(0,nr_numbers):
    password_list+=random.choice(numbers)    

print(password_list)  
random.shuffle(password_list)      


