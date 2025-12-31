for value in range(15):
    if value % 2 == 0:
        continue  # Skip even numbers
    if value > 11:
        break  # Exit loop if value is greater than 11
    print(value)