class computer:
    def __init__(self): # constructor
        print("constructor called")
        # inti method is called automatically when an object of the class is created
        # self is a reference to the current instance of the class
        # memory = '2TB' # local variable
        self.memory = '2TB' # instance attribute
    ram = '32GB' # class attribute/ property/ variable
    def config(self): # self is a reference to the current instance of the class
        print("i5, 16GB, 1TB")
    #pass
# properties
# methods

pc1 = computer() # creating an object of class computer
computer.config(pc1) # calling method config using class name and passing the object pc1
pc1.config() # calling method config using the object pc1
# Both calls above will output: i5, 16GB, 1TB
# In the first call, we explicitly pass the object pc1 to the method config.
# In the second call, pc1.config(), Python automatically passes pc1 as the first argument to the method config.

# pc1 = computer
# print(type(pc1))
# # <class 'type'>  this shows that pc1 is an instance of class 'type' which is the metaclass for all classes in python.

# pc2 = computer()
# print(type(pc2))
# # <class '__main__.computer'>  this shows that pc2 is an instance of the class 'computer' defined in the __main__ module.   
# # Here, pc2 is an instance of the class computer, and its type is shown as __main__.computer, indicating that the class computer is defined in the main module where the script is executed.
# # pc2 is an object of class computer

pc1.cpu = 'i7' # adding attribute cpu to object pc1
print(pc1.cpu) # accessing attribute cpu of object pc1
# Output: i7
pc2 = computer() # creating another object of class computer
print(pc2.cpu) # this will give error as cpu attribute is not defined for pc2 object
# AttributeError: 'computer' object has no attribute 'cpu'

print(pc1.ram) # accessing class attribute ram using object pc1
# Output: 32GB  
print(pc2.ram) # accessing class attribute ram using object pc2
# Output: 32GB
# both pc1 and pc2 can access the class attribute ram
print(computer.ram) # accessing class attribute ram using class name
# Output: 32GB
# class attributes can be accessed using class name or object name

print(pc1.memory) # this will give error as memory is a local variable inside __init__ method
# AttributeError: 'computer' object has no attribute 'memory'

print(pc1.memory) # accessing instance attribute memory of object pc1
# Output: 2TB
print(pc2.memory) # accessing instance attribute memory of object pc2
# Output: 2TB