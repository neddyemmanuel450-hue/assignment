
while True:

    user_input = input("Enter a valid percentage mark (0-100): ")


    mark = int(user_input)

    if mark < 0 or mark > 100:
        print("Invalid mark. Enter a value between 0 and 100.")
    else:

        print(f"Mark recorded: {mark}")


        break

