# Program to guess a secret number
# Tapiwa Hakurotwi II Nyemba
# 28 November 2026

# importing modules
from random import randint

# user input with error handling
while True:
    num = int(input('Guess a number between 1 and 10 exclusive: '))
    if 1 <= num <= 10:
        break
    else:
        print('Your number is not between 1 and 10')

# Comparing computer generated number and guessed number

num2 = randint(1,10)
if num == num2:
    print(f'Your guess is right. {num} is equal to {num2}')
else:
    print(f'Your guess is wrong, Try again. {num} is not equal to {num2}')


