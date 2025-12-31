class A: # Base class/Parent class
    def f1(self):
        return "f1 from class A"
    def f2(self):
        return "f2 from class A"
    
class B(A): # Derived class/Child class
    def f3(self):
        return "f3 from class B"  
    def f4(self):
        return "f4 from class B"  
    
obj1 = A()
obj2 = B()
print(obj1.f1())  # Output: f1 from class A
print(obj1.f2())  # Output: f2 from class A 
print(obj2.f1())  # Output: f1 from class A
print(obj2.f2())  # Output: f2 from class A
print(obj2.f3())  # Output: f3 from class B
print(obj2.f4())  # Output: f4 from class B

# Inheritance allows class B to reuse code from class A without redefining it.
# This promotes code reusability and establishes a hierarchical relationship between classes.
# Inheritance is a fundamental concept in Object-Oriented Programming (OOP) that enables the creation of new classes based on existing ones.

class C(B): # Multi-level Inheritance
    def f5(self):
        return "f5 from class C"
    
obj3 = C()
print(obj3.f1())  # Output: f1 from class A
print(obj3.f3())  # Output: f3 from class B
print(obj3.f5())  # Output: f5 from class C
# Multi-level inheritance allows class C to inherit from class B, which in turn inherits from class A.
# This creates a chain of inheritance, enabling class C to access methods from both class B and class

class D(A, B): # Multiple Inheritance
    def f6(self):
        return "f6 from class D"
obj4 = D()
print(obj4.f1())  # Output: f1 from class A
print(obj4.f3())  # Output: f3 from class B
print(obj4.f6())  # Output: f6 from class D A.
# Multiple inheritance allows class D to inherit from both class A and class B.
# This enables class D to access methods from both parent classes, promoting code reuse across different class hierarchies.
