# Write an algorithm that fills a vector of 30 positions with numbers between 1 and 15 randomly selected by the computer. After that, ask the user to enter a number (key), and your program should show in which positions that key was found. Also show how many times the key was selected.

def exercise_80():   
   from random import randint
   
   vectors = list()
   count = 0
   
   for _ in range(30):
       vectors.append(randint(1,15))
   
   key = int(input('Enter a key: '))
   if key in vectors:
       print('Key found in: ', end=' ')
       for position in vectors:
           if key == position:
               print(count, end=' ')
           count += 1