
#  PASSWORD GENERATOR 
import random
letters=['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm',
 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

numbers=['0','1','2','3','4','5','6','7',
         '8','9']

symbols= [
    '!', '@', '#', '$', '%', '^', '&', '*', '(', ')',
    '-', '_', '=', '+', '[', ']', '{', '}',
    ';', ':', "'", '"', ',', '.', '<', '>',
    '/', '?', '\\', '|', '`', '~'
]


print("Welcome to password Generator")

n_letters=int(input("How many letters you want to enter"))
n_numbers=int(input("How many numbers you want to enter"))
n_symbols=int(input("How many symbols you want to enter"))

password_list=[]
for i in range(1,n_letters+1):
    char=random.choice(letters)
    password_list.append(char)

print(password_list)

for i in range(1,n_numbers+1):
    char=random.choice(numbers)
    password_list.append(char)
print(password_list)

for i in range(1,n_symbols+1): 
    char=random.choice(symbols)
    password_list.append(char) 
print(password_list)

random.shuffle(password_list)
print(password_list) 

password=""

for char in password_list:
    password+=char
print(password)
