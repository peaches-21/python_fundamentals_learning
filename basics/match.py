num = 3

match num:
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case 4:
        print("Four")
    case 5:
        print("Five")
    case _:
        print("Incorrect Number")

match num:
    case n if n % 2 == 0:
        print("Even")
    case _:
        print("Odd")