numbers = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "0"]
letters = ["q", "w", "e", "r", "t", "y", "u", "i", "o", "p", "a", "s", "d", "f", "g", "h", "j", "k", "l", "z", "x", "c", "v", "b", "n", "m"]
symbols = ["!", "@", "#", "$", "%", "^", "&", "*", "?"]

import random

nr_numbers = int(input("how many numbers do you want?: "))
nr_symbols = int(input("how many symbols do you want?: "))
nr_letters = int(input("how many letters do you want?: "))

password_list = []

for number in range(0, nr_numbers + 1):
    password_list += random.choice(numbers)
for symbol in range(0, nr_symbols + 1):
    password_list += random.choice(symbols)
for letter in range(0, nr_letters + 1):
    password_list += random.choice(letters)

password = ""
random.shuffle(password_list)
for element in password_list:
    password += element
print(password)