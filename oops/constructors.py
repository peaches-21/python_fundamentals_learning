class Abc:
    def __new__(cls):
        print("Constructor called") # __new__ method is called to create a new instance of the class
        return super(Abc, cls).__new__(cls) # calling the superclass's __new__ method to actually create the instance
    def __init__(self):
        print("Abc init called")
    def Show(self):
        print("Abc in called")

obj1 = Abc()  # creating an object of class Abc
obj1.Show() # without calling __init__
# Output: Abc in called

obj2 = Abc()  # creating another object of class Abc
obj2.Show() # calling __init__
# Output: Abc in called
# Abc init called

# obj3 =  Abc.__new__(Abc) # creating object using __new__ method
# obj3.Show() # calling Show method
# # Output: Abc in called

obj4 = Abc.__new__(Abc) # calling __init__ method
obj4.__init__()
obj4.Show() # calling Show method 
# Output: Abc init called
# Abc in called 
# This shows that __new__ is responsible for creating the instance, while __init__ initializes it.
# When an object is created, __new__ is called first to create the instance, followed
# by __init__ to initialize the instance attributes.
# The __new__ method is a static method that takes the class as its first argument and returns a new instance of the class.
# The __init__ method is an instance method that takes the instance (self) as its first argument and initializes the instance attributes.
# In the above code, we see how __new__ and __init__ work together in the object creation process.
