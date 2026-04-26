import uuid
class Actor:
    __id : str
    name : str
    role : str

    def __init__(self, name:str, role:str):
        self.__id = str(uuid.uuid4())
        self.name = name
        self.role = role

    @property
    def id(self):
        return self.__id
    
    def __str__(self):
        return f"{self.name} as {self.role}"
    
    def actor_info(self):
        return f"ActorId: {self.__id}\nName: {self.name}\nRole: {self.role}"