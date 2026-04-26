
import copy
from models.Actor import Actor


class Film:
    __id : str
    title : str
    genre : str
    director : str
    year : int
    studio : str
    duration_min: int
    __actors : list[Actor]

    def __init__(self, title:str, genre:str, director:str, year:int, studio:str, duration_min:int, actors:list[Actor]):
        self.__id = id(self)
        self.title = title
        self.genre = genre
        self.director = director
        self.year = year
        self.studio = studio
        self.duration_min = duration_min
        self.__actors = actors

    @property
    def id(self):
        return self.__id

    @property
    def actors(self):
        return copy.deepcopy(self.__actors)
    
    def add_actor(self, actor:Actor):
        self.__actors.append(actor)
    
    def remove_actor(self, actor:Actor):
        self.__actors.remove(actor)

    def __str__(self):
        return f"{self.title} ({self.year}), directed by {self.director}"
        

    