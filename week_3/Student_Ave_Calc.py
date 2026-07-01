choice = "Y"

while choice.upper() == "Y":
    mark1 = float(input("Enter Quiz Mark 1: "))
    mark2 = float(input("Enter Quiz Mark 2: "))
    mark3 = float(input("Enter Quiz Mark 3: "))

    average = (mark1 + mark2 + mark3) / 3

    print("Average Mark:", average)

    if average >= 50:
        print("PASS")
    else:
        print("FAIL")

    choice = input("Enter another student? (Y/N): ")

print("Program Ended")