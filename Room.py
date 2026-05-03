
class Room:
    def __init__(self,room_no:int,capacity:int = 4,id=None,hall = None ):
        self.id = id
        self.room_no = room_no
        self.capacity = capacity
        self.hall = hall
        self.students = []
    

    def add_students(self,student):
        if self.capacity == len(self.students):
            print("This room is full. Look for another room")
            return False 
        else:
            self.students.append(student)
            print(f"{student} added successfully to room: {self.room_no}")
            return True
            

    def __str__(self):
        return str(self.room_no)






""" 
self.students = []



"""