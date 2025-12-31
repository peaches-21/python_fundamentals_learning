# everything in python is object
a = 5
b = 5
# ⁠The ⁠ id() ⁠ Function – Checking the unique memory address of objects and how Python sometimes reuses them
# Memory Optimization – How Python saves space by reusing small integers and immutable objects
# String Interning – Why frequently used strings like ⁠ "Navin" ⁠ are reused for efficiency
# ⁠Garbage Collection – Python’s automatic system that frees memory by removing unused objects

x = 10 
type(x) # class 'int'
pi = 3.14 
type(pi) # class 'float'
c = 6 + 8j 
type(x) # class 'complex'
a = 2
b = 3 
c = complex(a,b) #  2+3j
type(x) # class 'complex'
k = int(pi) #  class 'int' 3
p = float(k) #  class 'float' 3.0
r = range(0,10)
type(r) # class 'range'
list(r) # TypeError: 'list' object is not callable
set(r) # {0,1,2,3,4,5,6,7,8,9}
set(range(2,11,2)) # {2,4,6,8,10}