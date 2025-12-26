num1 = int(input("Enter a number: "))
num2 = int(input("Enter a dividing number: "))

if num1 % num2 == 0:
    print("The first number",num1 ," is divisible by the dividing number", num2)
else:
    print("The first number", num1, "is not divisible by", num2)

print("The result of the division was", num1/ num2)