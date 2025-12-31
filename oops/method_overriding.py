class A:
    def display(self):
        print("Method from class A")
class B(A):
    pass

obj1 = B()
obj1.display()  # This will call the method from class A
# Output: Method from class A

class C(A):
    def display(self):
        print("Method from class C")    

obj2 = C()
obj2.display()  # This will call the overridden method from class C
# Output: Method from class C
# Explanation:
# In this example, class B inherits from class A without overriding the display method, 
# so when we call display on an instance of B, it uses the method from A.
# In contrast, class C overrides the display method, so when we call display on an instance of C, 
# it uses the method defined in C
