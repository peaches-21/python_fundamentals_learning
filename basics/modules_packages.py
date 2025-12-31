# defination of modules and packages in Python
# A module is a single file (or files) that are imported under one import and used.
# A package is a collection of modules in directories that give a package hierarchy.
# Creating a module
# Create a file named mymodule.py with the following content:
def greet(name):
    return f"Hello, {name}!"
def add(a, b):
    return a + b
# Using the module
import mymodule
result = mymodule.greet("Alice")
print(result)  # Output: Hello, Alice
sum_result = mymodule.add(5, 3)
print(sum_result)  # Output: 8  
# Creating a package
# Create a directory named mypackage with the following structure:  
# mypackage/
#     __init__.py
#     module1.py
#     module2.py
# In module1.py
def func1():
    return "Function 1 from module 1"
# In module2.py
def func2():
    return "Function 2 from module 2"
# In __init__.py
from .module1 import func1
from .module2 import func2
# Using the package
import mypackage
result1 = mypackage.func1()
print(result1)  # Output: Function 1 from module 1
result2 = mypackage.func2()
print(result2)  # Output: Function 2 from module 2
# The above examples demonstrate how to create and use modules and packages in Python.