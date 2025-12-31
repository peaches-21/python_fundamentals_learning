def sqaure(num):
    return num * num

def cube(num):
    return num * num * num

def operate(num, operation): # higher-order function
    return operation(num) # calling the passed function

result1 = operate(5, sqaure) # higher-order function usage
result2 = operate(3, cube) # higher-order function usage
print("Square of 5:", result1)
print("Cube of 3:", result2)
# Output:   
# Square of 5: 25
# Cube of 3: 27

def operation_func(nums, operation): 
    for n in nums:
        result = operation(n)
        print(f"Operation result for {n}: {result}") 

nums = [1, 2, 3, 4, 5] # list of numbers
operation_func(nums, sqaure)
operation_func(nums, cube)
# Output:
# Operation result for 1: 1 
# Operation result for 2: 4
# Operation result for 3: 9
# Operation result for 4: 16
# Operation result for 5: 25
# Operation result for 1: 1
# Operation result for 2: 8
# Operation result for 3: 27
# Operation result for 4: 64
# Operation result for 5: 125

# In this example, 'operate' is a higher-order function that takes another function as an argument and applies it to a number.