# Develop an algorithm that reads two values ​​from the keyboard and passes these values ​​to a Sumor() procedure that will calculate and display the sum between them.

def exercise_90():   
   value1 = float(input('Enter a value: '))
   value2 = float(input('Enter another value: '))
   
   def Sumor():
       print(f'Sum: {value1+value2}')
   
   Sumor()