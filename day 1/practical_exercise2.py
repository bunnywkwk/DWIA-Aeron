math = float(input("Enter Math: "))
science = float(input("Enter Sceince: "))
english = float(input("Enter English: "))

average = (math + science + english) / 3

print("Average Grade:{:.2f}".format(average))

if average < 75:
    print("You failed the semester")   
elif math < 75 or science < 75 or english < 75:
    print("Congrats!\nYou passed the semester,\nbut you need to retake the following subject(s): ")
    if math < 75:
        print(" - math")
    if science < 75:
        print(" - Science")
    if english < 75:
        print(" - English")
else:
    print("Congratulations! You passed this semester.")