import sys

def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers"
    elif n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)  # Calculate factorial recursively

factorial1 = factorial(5)
print(factorial1)  # Output: 120    


# To prevent maximum recursion depth exceeded error for large n
sys.setrecursionlimit(2000)
print(sys.getrecursionlimit())  # Output: 2000

count = 1 # Global variable to track the count of recursive calls

def recursive_countdown(n):
    global count # Access the global count variable
    if n <= 0:
        print("Countdown finished!")
    else:
        print(f"Count: {count}, Number: {n}")
        count += 1 # Increment the count
        recursive_countdown(n - 1)  # Recursive call

recursive_countdown(5)
# Output:
# Count: 1, Number: 5       
# Count: 2, Number: 4
# Count: 3, Number: 3
# Count: 4, Number: 2
# Count: 5, Number: 1
# Countdown finished!
# Note: The count variable increments with each recursive call        