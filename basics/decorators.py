def divide(a, b):
    if a < b:
        a,b = b,a # Swap to ensure a is greater than b
    return a / b

result1 = divide(2, 8)
print(result1)  # Output: 4.0

def subtract(a, b):
    if a < b:
        a,b = b,a # Swap to ensure a is greater than b
    return a - b

result2 = subtract(3, 10)
print(result2)  # Output: 7

# The above functions ensure that the first argument is always greater than or equal to the second argument before performing the operation.
#define a decorator to enforce the order of arguments
def ensure_greater_first(func):
    def wrapper(a, b):
        if a < b:
            a, b = b, a  # Swap to ensure a is greater than b
        return func(a, b)
    return wrapper

#apply the decorator to the functions
@ensure_greater_first
def divide(a, b):
    return a / b
@ensure_greater_first
def subtract(a, b):
    return a - b
result1 = divide(2, 8)
print(result1)  # Output: 4.0   
result2 = subtract(3, 10)
print(result2)  # Output: 7

subtract = ensure_greater_first(subtract)
divide = ensure_greater_first(divide)
result1 = divide(2, 8)
print(result1)  # Output: 4.0
result2 = subtract(3, 10)
print(result2)  # Output: 7
