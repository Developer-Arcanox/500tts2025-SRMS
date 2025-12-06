# C - Create
# R - Read - One
# U - Update
# D - Delete


def userInput():
    id = int(input("Enter student's I'D: "))
    name = input("Enter student's name: ")
    age = int(input("Enter student's age: "))
    if age < 5 or age > 30:
        print("Invalid age")

        return False

    physics = int(input("Enter Physics's marks: "))
    if physics < 0 or physics > 100:
        print("Physics marks out of range")

        return False

    chemistry = int(input("Enter Chemistry's marks: "))
    if chemistry < 0 or chemistry > 100:
        print("Chemistry marks out of range")

        return False

    mathematics = int(input("Enter Mathematics's marks: "))
    if mathematics < 0 or mathematics > 100:
        print("Mathematics marks out of range")

        return False

    totalMarks = physics + chemistry + mathematics
    averageMarks = totalMarks / 3
    grade = ""

    if averageMarks > 90:
        grade = "S"
    elif averageMarks > 80:
        grade = "A"
    elif averageMarks > 70:
        grade = "B"
    elif averageMarks > 60:
        grade = "C"
    elif averageMarks > 50:
        grade = "D"
    else:
        grade = "E"

    return (
        id,
        name,
        age,
        physics,
        chemistry,
        mathematics,
        totalMarks,
        averageMarks,
        grade,
    )


def addStudent():
    userData = userInput()

    if not userData:
        return

    file = open(FILE, "a")

    file.write(
        f"{userData[0]},{userData[1]},{userData[2]},{userData[3]},{userData[4]},{userData[5]},{userData[6]},{userData[7]},{userData[8]}\n"
    )

    file.close()

    print("Student added successfully")


def readAllStudents():
    file = open(FILE, "r")

    data = file.readlines()

    if not data:
        print("No record found")
        return
    else:
        for record in data:
            studentData = record.split(",")
            print(
                f"I'D: {studentData[0]} | Name: {studentData[1]} | Age: {studentData[2]} | Physics: {studentData[3]} | Chemistry: {studentData[4]} | Mathematics: {studentData[5]} | Total Marks: {studentData[6]} | Average marks: {studentData[7]} | Grade: {studentData[8]}\n"
            )

    file.close()


#======================== Main Logic

FILE = "students.txt"
twoLine = "\n\n"
fiveLine = "\n\n\n\n\n"

while True:
    print("Press 1 to add student")
    print("Press 2 to read all students")
    print("Press 3 to read student by I'D")
    print("Press 4 to update student")
    print("Press 5 to delete student")
    print("Press 6 to exit program")
    print()

    choice = int(input("Enter your choice: "))

    if choice == 1:
        addStudent()
    elif choice == 2:
        readAllStudents()
    elif choice == 3:
        pass
    elif choice == 4:
        pass
    elif choice == 5:
        pass
    elif choice == 6:
        print(twoLine + "Exiting Program...")
        break
    else:
        print(twoLine + "Invalid Choice")
        print("=====================================")
        print(fiveLine)



# 1. Define Main Logic
# 2. Create addStudent function
# 3. Create userInput function
# 4. Create readAllStudents function