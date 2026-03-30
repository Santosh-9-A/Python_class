"""
MULTIPLICATION TABLE GENERATOR

"""


print("-------Multiplication Table Generator--------")

n = int(input("Enter multiplication of n: "))

for i in range(1, 11):
    print(f"{n} * {i} = {n*i}")