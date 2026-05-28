# Create a program that has a function called Average(), which will receive two grades from a student and return their average to the main program.

def exercise_96():   
   note1 = float(input('Note 1: '))
   note2 = float(input('Note 2: '))
   
   def Average():
       print(f'Average: {note1 + note2 / 2}')
   
   Average()