# [CHALLENGE] Create a program that reads the lengths of three line segments. Analyze their lengths and determine if it's possible to form a triangle with these lines. Mathematically, for three segments to form a triangle, the length of each side must be less than the sum of the other two.

def exercise_25():   
   l1 = int(input('Line segment 1: '))
   l2 = int(input('Line segment 2: '))
   l3 = int(input('Line segment 3: '))
   
   if l1 < l2 + l3 and l2 < l1 + l3 and l3 < l1 + l2:
       print('It is possible to form a triangle with these segments.')