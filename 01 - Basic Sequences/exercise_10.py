# Write an algorithm that reads the width and height of a wall, calculates and displays the area to be painted and the amount of paint needed for the job, knowing that each liter of paint covers an area of ​​2 square meters.

def exercise_10():   
   width = float(input('Wall width in meters: '))
   height = float(input('Wall height in meters: '))
   area = width*height
   print(f'Area to be painted: {area} m²')
   print(f'Amount of paint needed: {area/2} L')