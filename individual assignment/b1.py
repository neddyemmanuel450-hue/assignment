
mark = -1

while mark < 0 or mark > 100:
    mark = int(input("Enter a value between 0 and 100: "))

    if 0 <= mark <= 100:
        print("Mark recorded:", mark)
    else:
        print("Invalid mark. Enter a value between 0 and 100.")