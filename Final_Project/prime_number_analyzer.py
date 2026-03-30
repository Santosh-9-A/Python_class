"""
PRIME NUMBER ANALYZER

"""

print("------Prime Number Analyzer-------")

n = int(input("Enter the number: "))

if n>1:
    
    if n%2==0:
        print(f"{n} is not prime number.")

    else:
        print(f"{n} is prime number.")

else:
    print(f"{n} is not prime number.")