class A:
    def __init__(self):
        print("A's __init__ called")

    def f1(self):
        print("A's f1 called")

class B(A):
    def __init__(self):
        super().__init__() # Calling the parent class's __init__ method so that A's initialization code runs
        print("B's __init__ called")

    def f2(self):
        print("B's f2 called")      

obj = B()
obj.f1()
obj.f2()        
# Without super() in B's __init__ method, the output would be:
# Output:
# B's __init__ called
# A's f1 called
# B's f2 called

# When you create an instance of B, it will call B's __init__ method, which in turn calls A's __init__ method using super(). 
# Output:
# A's __init__ called
# B's __init__ called
# A's f1 called
# B's f2 called   
# This demonstrates the use of super() to call the parent class's __init__ method.
# Demonstrating the use of super() in class inheritance

class C(A):
    def __init__(self):
        super().__init__()
        print("C's __init__ called")  

    def f1 (self):
        super().f1()
        print("C's overridden f1 called")    
obj_c = C()
obj_c.f1()
# Output:
# A's __init__ called
# C's __init__ called
# A's f1 called
# C's overridden f1 called
# Demonstrating the use of super() in class inheritance