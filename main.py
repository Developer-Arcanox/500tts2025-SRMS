# C - Create
# R - Read - One
# U - Update
# D - Delete


def userInput(studentData, value=0):
    id = studentData[0]
    name = [1]
    age = [2]
    physics = [3]
    chemistry = [4]
    mathematics = [5]
    totalMarks = [6]
    averageMarks = [7]
    grade = [8]

    if value == 0:
        id = int(input("Enter student's I'D: "))

    if value == 0 or value == 1:
        name = input("Enter student's name: ")

    if value == 0 or value == 2:
        age = int(input("Enter student's age: "))

        if age < 5 or age > 30:
            print("Invalid age")

            return False

    if value == 0 or value == 3:
        physics = int(input("Enter Physics's marks: "))
        if physics < 0 or physics > 100:
            print("Physics marks out of range")

            return False

    if value == 0 or value == 4:
        chemistry = int(input("Enter Chemistry's marks: "))
        if chemistry < 0 or chemistry > 100:
            print("Chemistry marks out of range")

            return False

    if value == 0 or value == 5:
        mathematics = int(input("Enter Mathematics's marks: "))
        if mathematics < 0 or mathematics > 100:
            print("Mathematics marks out of range")

            return False

    if value != 1 and value != 2:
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
    userData = userInput(["_"] * 9)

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


def readStudent():
    id = int(input("Enter student's I'd: "))

    file = open(FILE, "r")

    data = file.readlines()

    if not data:
        print("No record found")
        return
    else:
        for record in data:
            studentData = record.split(",")

            if int(studentData[0]) == id:
                print(
                    f"I'D: {studentData[0]} | Name: {studentData[1]} | Age: {studentData[2]} | Physics: {studentData[3]} | Chemistry: {studentData[4]} | Mathematics: {studentData[5]} | Total Marks: {studentData[6]} | Average marks: {studentData[7]} | Grade: {studentData[8]}\n"
                )
                return

    file.close()


def updateStudent():

    id = int(input("Enter student's I'd: "))

    file = open(FILE, "r")

    data = file.readlines()

    dataToStore = []

    if not data:
        print("No record found")
        return
    else:
        for record in data:
            studentData = record.split(",")

            if int(studentData[0]) == id:
                print("\tPress 1 to update name")
                print("\tPress 2 to update age")
                print("\tPress 3 to update Physics")
                print("\tPress 4 to update Chemistry")
                print("\tPress 5 to update Mathematics")

                update_val = int(input("Enter key: "))

                userData = userInput(studentData, update_val)

                if update_val == 1:
                    dataToStore.append(
                        f"{studentData[0]},{userData[1]},{studentData[2]},{studentData[3]},{studentData[4]},{studentData[5]},{studentData[6]},{studentData[7]},{studentData[8]}\n"
                    )
                elif update_val == 2:
                    dataToStore.append(
                        f"{studentData[0]},{studentData[1]},{userData[2]},{studentData[3]},{studentData[4]},{studentData[5]},{studentData[6]},{studentData[7]},{studentData[8]}\n"
                    )
                elif update_val == 3:
                    dataToStore.append(
                        f"{studentData[0]},{studentData[1]},{studentData[2]},{userData[3]},{studentData[4]},{studentData[5]},{userData[6]},{userData[7]},{userData[8]}\n"
                    )
                elif update_val == 4:
                    dataToStore.append(
                        f"{studentData[0]},{studentData[1]},{studentData[2]},{studentData[3]},{userData[4]},{studentData[5]},{userData[6]},{userData[7]},{userData[8]}\n"
                    )
                elif update_val == 5:
                    dataToStore.append(
                        f"{studentData[0]},{studentData[1]},{studentData[2]},{studentData[3]},{studentData[4]},{userData[5]},{userData[6]},{userData[7]},{userData[8]}\n"
                    )

            else:
                dataToStore.append(record)

    file.close()

    file = open(FILE, "w")

    file.writelines(dataToStore)

    file.close()

    print(twoLine + "Student updated successfully" + twoLine)


def deleteStudent():
    id = int(input("Enter student's I'd: "))

    file = open(FILE, "r")

    data = file.readlines()

    dataToStore = []

    if not data:
        print("No record found")
        return
    else:
        for record in data:
            studentData = record.split(",")

            if int(studentData[0]) != id:
                dataToStore.append(record)

    file.close()

    file = open(FILE, "w")

    file.writelines(dataToStore)

    file.close()


# ======================== Main Logic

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
        readStudent()
    elif choice == 4:
        updateStudent()
    elif choice == 5:
        deleteStudent()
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


# 1,Suraj,12,23,34,45,102,34.0,E
# 2,Vishal,17,23,34,45,102,34.0,E
