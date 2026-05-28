"""Develop a program that randomly selects 20 numbers between 0 and 10 and displays on the screen:
    a) Which numbers were drawn
    b) How many numbers are greater than 5
    c) How many numbers are divisible by 3"""

def exercise_50():   
   from random import randint
   
   nums = list()
   num5 = 0
   num3 = 0
   while len(nums) < 20:
       number = randint(0,10)
       nums.append(number)
       if number > 5:
           num5 += 1
       if number % 3 == 0:
           num3 += 1
       
   print(f'Drawn numbers: {nums}')
   print(f'Numbers above 5: {num5}')
   print(f'Numbers divisible by 3: {num3}')