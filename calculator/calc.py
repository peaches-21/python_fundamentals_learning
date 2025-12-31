# print("In calc ",__name__)

def add():  
    return "Addition"

def subtract():  
    return "Subtraction"

print(add())    
print(subtract())
# output when run directly:
# Addition
# Subtraction

if __name__ == "__main__": # this block runs only when calc.py is executed directly
    print(add())    
    print(subtract())