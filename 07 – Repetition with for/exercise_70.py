""" [CHALLENGE] Write a program that displays the first 10 elements of the Fibonacci sequence:
    1 1 2 3 5 8 13 21... """

def exercise_70():   
   count = 0
   print('1, 1', end=', ')
   
   while True:
       if count == 0:
           n1 = 1
           n2 = 1
       n = n1 + n2
       print(n, end=','  if count != 7 else '')
       n2 = n1
       n1 = n
       count += 1
       if count == 8:
           break