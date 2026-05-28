# Develop a program that reads an integer and displays whether it is EVEN or ODD.

def exercise_20():   
   num = int(input('Number: '))
   
   if num % 2 == 0:
       print(f'The number {num} is pair.')
   else:
       print(f'The number {num} is odd.')