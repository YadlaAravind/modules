#math module

import math
print(math.pi)
print(math.pi*34)
print(math.sqrt(2))
print(math.log(10))
print(math.sin(30))
print(math.tan(10))
print(math.pow(2,4))
print(math.ceil(59))
print(math.floor(5.8))
print(math.floor(0.3))
print(math.floor(8))


#from key word
'''from math import pi,log,sqrt,pow
print(pi)
print(log(3))
print(sqrt(4))
print(pow(5,6))

'''
#system module "sys"
'''import sys
print(sys.path)
print(sys.version)

for i in sys.path:
    print(i)'''

#os module
'''
import os
print(os.path)
print(os.getcwd)
print(os.mkdir("ajay"))
print(os.listdir())'''



#random module
'''
import random
a=random.sample(range(10,30),5)
print(a)

#randint
import random
a=random.randint(10,20)
print(a)

#choice
import random
a=[10,20,30,40,50]
b=random.choice(a)
print(b)'''


#dice
'''

import random
while True:
    a=int(input("enter the roll of dice:"))
    b=random.randint(1,6)
    print(b)
    option=input("roll again?(y/n)")
    if option =="y":
        continue
      
    elif option=="n":
        break
    else:
        print("invalid sintax:")'''
