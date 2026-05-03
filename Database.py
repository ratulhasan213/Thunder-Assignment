import mysql.connector
from Hall import Hall
from Room import Room
from Student import Student
connection = mysql.connector.connect(
    host="localhost",
    user="root",        
    password="password",
    database="HallManagement"
)

# print("Connected successfully!")

cursor = connection.cursor()

halls = {}
rooms = {}


def fetchEverythingfromDatabase():
    cursor.execute("SELECT * FROM Halls")
    h_row = cursor.fetchall()

    for info in h_row:
        id,hall_name,number_of_rooms = info
        hall = Hall(id = id,name = hall_name,number_of_rooms = number_of_rooms)
        halls[id] = hall



    cursor.execute("SELECT * FROM Rooms")
    r_row = cursor.fetchall()

    for info in r_row:
        id,room_no,capacity,hall_id = info
        hall = halls[hall_id]
        room = Room(id = id,room_no = room_no,capacity = capacity,hall = hall)
        rooms[id] = room
        hall.rooms.append(room)
    


    cursor.execute("SELECT * from Students")
    s_row = cursor.fetchall()

    for info in s_row:
       id, student_name, roll, dept, room_id = info
       room = rooms[room_id]
       student = Student(id=id,name=student_name,roll=roll,dept=dept,room = room,hall = room.hall)
       room.students.append(student)




def addStudent(student):
   cursor.execute(
    "INSERT INTO Students(id,student_name,roll,dept,room_id) VALUES (%s,%s,%s,%s,%s)",
    (student.id, student.name, student.roll, student.dept, student.room.id)
    )
   connection.commit()
   print(f"\n{student} added to database\n")



def getStudentById(id):
   cursor.execute("SELECT * FROM Students WHERE id = %s",(id,))
   st_info = cursor.fetchone()

   if st_info:
    id,student_name,roll,dept,room_id = st_info
    room = rooms[room_id]
    return Student(id=id,name=student_name,roll=roll,dept=dept,room = room,hall = room.hall)
   
   else:
     return None





""" 
Columns:
	id	int AI PK
	hall_name	varchar(100)
	number_of_rooms	int

   
   Columns:
	id	int AI PK
	room_no	int
	capacity	int
	hall_id	int


 """













""" 

import mysql.connector

db_name = "pyhton_test_db"

mydbConnection = mysql.connector.connect (

    host = "localhost",
    user = "root",
    passwd = "password",
    database = db_name
)

"""