print("------------------Grade Tool------------------")


while True:


    grade = float(input("Enter your percentage: "))

    """ if grade < 1 or grade > 100:
        print("Invalide percentage. Enter correct precentage.")
        continue"""

    if grade >= 100 or grade > 90:
        print("Grade A+")

    elif grade >= 90 or grade > 80:
        print("Grade A")

    elif grade >= 80 or grade > 70:
        print("Grade B+")

    elif grade >= 70 or grade > 60:
        print("Grade B")

    elif grade >= 60 or grade > 50:
        print("Grade C+")

    elif grade >= 50 or grade >= 40:
        print("Grade C")

    else:
        print("Fail. Please try next year.")
        break