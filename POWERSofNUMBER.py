base = int(input("Enter the base number: "))
exp = int(input("Enter the exponent: "))

result = 1

for i in range(exp):
    result = result * base

print("Power of the number is:", result)
