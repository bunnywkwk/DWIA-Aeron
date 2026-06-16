math = float(input("Enter Math: "))
science = float(input("Enter Sceince: "))
english = float(input("Enter English: "))

average = (math + science + english) / 3
print("Average Grade: ", average)

if average >= 75:
    print("Congratulations!\nYou passed the semester.")
else:
    print("You failed the semester.")