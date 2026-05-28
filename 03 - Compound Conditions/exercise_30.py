""" [CHALLENGE] Rewrite algorithm 25, adding the feature to show what type of triangle will be formed:
    - EQUILATERAL: all sides equal
    - ISOSCELES: two sides equal
    - SCALENE: all sides different """

def exercise_30():   
   l1 = int(input('Semi-straight 1: '))
   l2 = int(input('Semi-straight 2: '))
   l3 = int(input('Semi-straight 3: '))
   
   if l1 < l2 + l3 and l2 < l1 + l3 and l3 < l1 + l2:
       print('It is possible to form a triangle', end=' ')
       if l1 == l2 and l2 == l3:
           print('equilateral.')
       elif l1 == l2 and l2 != l3 or l1 == l3 and l1 != l2:
           print('isosceles.')
       else:
           print('scalene.')