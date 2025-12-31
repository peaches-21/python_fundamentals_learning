#Working with Module
import math #module name is math

num = 25
result = math.sqrt(num) # sqrt is function
print(result)

# OR

from math import sqrt, pow

num = 25
result = sqrt(num) # sqrt is function
print(result)
result1 = pow(5,3)
print(result1)

#Swapping of variables
#1st assign c variable
#2nd a+b, a-b,a-b
#3rd bit a^b, a^b, a^b
#but in python simple
a = 5
b = 10
a,b=b,a
