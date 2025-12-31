a = 10 # global variable

def something():
    print("inside : ", a)

something()
print("outside : ", a)  
# Output:
# inside :  10      
# outside :  10
# Here, the variable 'a' is defined in the global scope and is accessible both inside and outside the function 'something()'.

def another_thing():
    a = 20 # local variable
    print("inside : ", a)

another_thing()
print("outside : ", a)
# Output:
# inside :  20
# outside :  10
# In this case, the variable 'a' inside the function 'another_thing()' is a local variable and does not affect the global variable 'a'.

def yet_another_thing():
    globals()['a'] = 30 # modifying global variable
    a =15 # local variable
    print("inside : ", a)

yet_another_thing()
print("outside : ", a)  
# Output:
# inside :  15      
# outside :  30
# Here, we modify the global variable 'a' using the globals() function inside 'yet
# _another_thing()'. The local variable 'a' inside the function does not affect the global variable.
# The final value of the global variable 'a' is changed to 30.
# This demonstrates the distinction between global and local variables in Python.    