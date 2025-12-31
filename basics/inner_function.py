def outer():
    print ("This is the outer function.")
    def inner():
        print ("This is the inner function.")
    return inner


my_inner_function = outer()
print(my_inner_function)
# Output:
# This is the outer function.
# <function outer.<locals>.inner at 0x...>

my_inner_function()
# When you run this code, it will output:
# This is the outer function.   
# This is the inner function.
# The inner function is returned by the outer function and can be called later.    