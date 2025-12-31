a = 5
b = 6
# c = a + b

c = a.__add__(b)
print(c)  # Output: 11
d = int.__add__(a, b)
print(d)  # Output: 11 

class Account:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def __str__(self): # operator overloading
        return f"Account holder: {self.name}, Balance: {self.balance}"    
    
    def __add__(self, other):
        return Account("combined", self.balance + other.balance)
    
    def __gt__(self, other):
        return self.balance > other.balance


user1 = Account("Alice", 5000)
user2 = Account("Bob", 3000)    
print(user1)
# Output: <__main__.Account object at 0x...>
print(user2)    
# Output: <__main__.Account object at 0x...>

print(user1)
# Output: Account holder: Alice, Balance: 5000
print(user2)    
# Output: Account holder: Bob, Balance: 3000
combined_account = user1 + user2
print(combined_account)
# Output: Account holder: combined, Balance: 8000

if user1 > user2:
    print(f"{user1.name} pays bill")
else:
    print(f"{user2.name} pays bill")
# Output: Alice pays bill
