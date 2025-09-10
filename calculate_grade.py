mark = int(input("Please enter student mark: "))
if mark >= 90:
    print("Congratulation! you won A Grade")
elif mark >= 80:
    print("Very good, you won B Grade")
elif mark >= 70:
    print("You get C grade")
elif mark >= 60:
    print("You get D grade")
elif mark <= 50:
    print("You failed the exam......")
else:
    print("Please enter a valid grade")