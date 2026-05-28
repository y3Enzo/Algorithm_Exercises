# Improve exercise 96, by creating in addition to the Average() function another function called Situation(), which will return to the main program whether the student is APPROVED, in RECOVERY, or FAILED. This new function will receive as a parameter the result returned by the Average() function.

def exercise_100():   
   def Average():
       note1 = float(input('Note 1: '))
       note2 = float(input('Note 2: '))
       average = (note1 + note2) / 2
       return average
   
   def Situation(averageNote):
       if averageNote < 4:
           return 'Failed!'
       elif averageNote >= 4 and averageNote < 6:
           return 'Recovery!'
       else:
           return 'Approved!'
   
   # i used ai to help me with this part cuz i didn't know it was possible to call a function from within a variable
   
   average_note = Average()
   situation = Situation(average_note)
   
   print(average_note)
   print(situation)