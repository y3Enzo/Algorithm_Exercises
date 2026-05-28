"""Develop an algorithm that reads the name, age, and gender of several people. The program will ask the user if they want to continue. At the end, show:
    a) The name of the oldest person
    b) The name of the youngest woman
    c) The average age of the group
    d) How many men are over 30 years old
    e) How many women are under 18 years old"""

def exercise_60():   
   
   names, ages, genders = list(), list(), list()
   bAge, lWAge, minorW, thirtyM, count = 0, 0, 0, 0, 0
   youngestW = ""
   
   while True:
       name = input('Name: ').strip().title()
       age = int(input('Age: '))
       gender = input('Gender [F/M]: ').strip().lower()
       answer = input('Continue? [Y/N]: ').strip().lower()
   
       names.append(name)
       ages.append(age)
       genders.append(gender)
   
       if age > bAge:
           bAge = age
           oldest = len(ages)
   
       if 'f' in gender:
           if count == 0:
               lWAge = age
           if age <= lWAge:
               youngestW = name
           if age < 18:
              minorW += 1
       else:
           if age > 30:
               thirtyM += 1
   
       count += 1
   
       if answer == 'n':
           break
   
   print(f'\nThe oldest person is {names[oldest-1]}')
   print(f'The youngest woman is {youngestW}')
   print(f'The average age of the group: {int(sum(ages)/len(ages))}')
   print(f'Number of men over 30 years of age: {thirtyM}')
   print(f'Number of women under 18 years of age: {minorW}')