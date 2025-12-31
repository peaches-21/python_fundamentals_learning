# print(__name__)
# # When this script is run directly, __name__ will be "__main__".
# # When this script is imported as a module, __name__ will be "demo".
# # This demonstrates the use of the special variable __name__.


# import calc

# print("in demo ", __name__) 
# # since we are importing calc, the __name__ in calc.py will not be "__main__" but "calculator.calc"
# # so the output will show that difference.  
# # This shows how __name__ changes based on the context of execution.
# # in calc  calculator.calc
# # in demo  __main__

from calc import *

result_add = add()
result_subtract = subtract()
print("Result of Addition:", result_add)
print("Result of Subtraction:", result_subtract)
# Output when run:
# Addition
# Subtraction
# Result of Addition: Addition
# Result of Subtraction: Subtraction
# This shows that functions can be imported and used directly.

# When this script is run directly, __name__ will be "__main__".
# When this script is imported as a module, __name__ will be "calc".    
# Result of Addition: Addition
# Result of Subtraction: Subtraction    