class Student:
    def __init__(self,name:str,roll:int,dept:str,id = None,room = None,hall = None):
        self.id = id
        self.name = name
        self.roll = roll
        self.dept = dept
        self.room = room
        self.hall = hall
    

    def __str__(self):
        return self.name
        