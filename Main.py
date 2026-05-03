from Database import halls,rooms,getStudentById,fetchEverythingfromDatabase,addStudent
from Student import Student


def printHallInfo(hall):
    for room in hall.rooms:
            print(f"|room_id: {room.id}||room_number: {room.room_no}||capacity: {room.capacity}||Already allocated students: {[student.name for student in room.students]}|")


def takeStudentInfo():
    id = int(input("Enter Student Id: "))
    name = input("Enter Student Name: ")
    roll = int(input("Enter Student Roll: "))
    dept = input("Enter Student Dept: ")

    print("\nNext Stage:\n")
    print("Please Select a Hall: \n")
    print(f"1.Bangabandhu Hall")
    print(f"2.Selim Hall")
    print(f"3.Shahidul Hall")
    print(f"4.Zia Hall")
    
    op = int(input())
    temp = ["Bangabandhu Hall","Selim Hall","Shahidul Hall","Zia Hall"]


    if op <=4 and op >=1:
        hall_name = temp[op-1]
        hall = None
        for value in halls.values():
            if value.name == hall_name:
                hall = value
                break
        print("Please select your desired room.")
        print("Please select One of these room id after looking carefully..\n")
        
        printHallInfo(hall)

        r_id = int(input("Enter Room id: "))

        if r_id in rooms.keys():
            room = rooms[r_id]
            student = Student(id = id,name = name,roll = roll,dept=dept,room = room,hall = hall)
            res = room.add_students(student)
            if res:
                addStudent(student)
            else:
                print("Something went Wrong")

        else:
            print("\nInvalid Room id\n")




def showStudentInfo():
    id = int(input("Enter Student Id: "))

    student = getStudentById(id)

    if student:
        print(f"Student Info: |id: {student.id}| |name: {student.name}| |roll: {student.roll}| |dept: {student.dept}| |hall: {student.hall}| |room: {student.room.room_no}|")
    else:
        print("Invalid Student Id")


    
        

fetchEverythingfromDatabase()
while True:
    print(f"Please select an option:")
    print(f"1.Lookig for Hall Accomodation.")
    print(f"2.Already Allocated.Looking for History")
    print(f"3.Exit")

    op = int(input())

    if op == 1:
        takeStudentInfo()
    elif op == 2:
        showStudentInfo()
    elif op == 3:
        break
    else:
        print("\n!!!!!Invalid Option!!!!!\n")
