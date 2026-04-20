import sys
number = input(enter a number∕n)

number = int(number)

for i range (1, 21):
    print('{number} x {multiplier} = {result}' 
          .format(number=number, multiplier=i, result=number*i))