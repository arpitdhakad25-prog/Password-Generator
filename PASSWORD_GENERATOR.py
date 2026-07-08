# create a PASSWORD GENERATOR

import random

letters = "abcdefghijklmnopqrstuvwxyz1234567890@#$%&*ABCDEFGHIJKLMNOPQRSTUVWXYZ"

user = int(input("enter length of password: "))

password = ""

for i in range(user):

    password = password + random.choice(letters)

print(password)
