#check whic number is large, the number get from input

number1 = int(input("Please enter first number: "))
number2 = int(input("Please enter second number: "))

if number1 > number2 and number1 != number2:
    print("Number1 is greater than number2")
elif number2 > number1 and number2 != number1:
    print("Number2 is greater than number1")
else:
    print("Number1 is less than number2")