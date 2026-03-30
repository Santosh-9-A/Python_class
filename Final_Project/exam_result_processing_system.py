"""  EXAM RESULT PROCESSING SYSTEM  """

print("--------Exam Result Processing System-------")

while True:

    number = float(input("Enter your exam precantage: "))

    if number < 0 or number > 100:
        print("Invalid percentage:")
        continue

    if number >90 :
        print("A+")

    elif number>80:
        print("A")

    elif number>70:
        print("B+")

    elif number>60:
        print("B")

    elif number>50:
        print("C+")

    elif number>40:
        print("C")

    else:
        print("Fail.")
        break
