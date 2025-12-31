from functools import reduce

nums = [4,2,3,6,5,7,8,10,9]

evens = [] # List to store even numbers

for n in nums:
    if n % 2 == 0:  # Check if the number is even
        evens.append(n)  # Add even number to the list    

print("Even numbers:", evens)

def is_even(n):
    return n % 2 == 0
evens4 = list(filter(is_even, nums)) # Using filter with a named function
print("Even numbers using named function : ", evens4) # Convert filter object to list for printing

evens1 = filter(lambda n: n % 2 == 0, nums) # Using filter to get even numbers
print("Even numbers using filter :", list(evens1)) # Convert filter object to list for printing

doubles = map(lambda n: n * 2, evens1) # Using map to double the even numbers
# Note: evens1 is exhausted after the first use, so this will not produce any output
#   To demonstrate map properly, we need to reapply filter
print("Doubles : ", list(doubles)) # Convert map object to list for printing

sum_of_evens = reduce(lambda a, b: a + b, evens) # Using reduce to sum the even numbers
print("Sum of even numbers :", sum_of_evens)    
# Note: evens1 is exhausted after the first use, so we need to reapply filter to get even numbers again
# To demonstrate reduce properly, we need to reapply filter
