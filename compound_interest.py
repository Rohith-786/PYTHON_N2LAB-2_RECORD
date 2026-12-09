str = input("Enter your name:")
print("Hi Mr.", str)
p = float(input("Enter your required amount " + str + ":"))
r = float(input("Enter the rate of interest:"))
t = float(input("Enter the time(in years) require: "))
amount = p * (1 + r / 100) ** t
ci = amount - p
print("The  final amount is :", amount)
print("The compound interest is :", ci) #the extra interest earned
