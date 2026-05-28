""" Create an application that displays the following countdown on the screen:
    0 3 6 9 12 15 18 Finished! """

def exercise_40():   
   num = 0
   
   while num != 18:
       print(num, end=" ")
       num += 3
   
   print('Finished!')