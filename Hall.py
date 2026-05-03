class Hall:
    def __init__(self,name:str,number_of_rooms:int,id=None):
        self.id = id
        self.name = name
        self.number_of_rooms = number_of_rooms
        self.rooms = []

    def __str__(self):
        return self.name
    
    
