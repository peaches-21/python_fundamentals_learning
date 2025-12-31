def add(num1 , num2 = 3): # Default argument
    return num1 + num2

result1 = add(2)
print(result1)  # Output: 5

def add(num1 , *num2): # Variable-length arguments
    sum = num1 # Initialize sum with num1 2
    # num2 is a tuple of additional arguments (4,5,3)
    for n in num2:
        sum += n
    return sum

result2 = add(2, 4, 5, 3)   
print(result2)  # Output: 14

def person(name, age):
    print("Name: ", name)
    print("Age:" , age)

person(age = 25, name = "John") # Keyword arguments    

def display_info(name, **kwargs): # Arbitrary keyword arguments
    print("Name:", name)
    for key, value in kwargs.items():
        print(f"{key}: {value}")    

display_info("Alice", age=30, city="New York", profession="Engineer")        