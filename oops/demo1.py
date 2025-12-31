class computer:
    def __init__(self):
        print("computer called")
        self.brand = 'Dell'  # instance attribute
        self.memory = '2TB'  # instance attribute
        self.ram = '32GB'  # instance attribute

    def config(self):
        print(f"Brand: {self.brand}, Memory: {self.memory}, RAM: {self.ram}")

com1 = computer()  # creating an object of class computer
com1.config()  # calling method config using the object com1
# The __init__ method is called automatically when an object of the class is created.
# The self parameter is a reference to the current instance of the class.
# Instance attributes like brand, memory, and ram are unique to each object.
# The config method accesses these attributes using self.
# computer called
# Brand: Dell, Memory: 2TB, RAM: 32GB

class computer1:
    def __init__(self, brand, memory, ram):
        print("computer1 called")
        self.brand = brand  # instance attribute
        self.memory = memory  # instance attribute
        self.ram = ram  # instance attribute

    def config(self):
        print(f"Brand: {self.brand}, Memory: {self.memory}, RAM: {self.ram}")
com2 = computer1("HP", "1TB", "16GB")  # creating another object of class computer1
com2.config()  # calling method config using the object com2
# Output: Brand: HP, Memory: 1TB, RAM: 16GB
# computer1 called
# The __init__ method takes additional parameters to set the instance attributes.

