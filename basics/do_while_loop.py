i = 1
while i <= 5:
    print("Iteration:", i)
    i += 1

print(i) # Outputs 6

while i <= 5:
    j = 1
    print("Hello ", end = "")
    while j <= 3:
        print("World ", end = "")
        j += 1
    print()
    i += 1

data = [2,'Priya', 4.5, 'John', 7, 'Doe']
index = 0
n = len(data)
while index < n:
    print(data[index])
    index += 1