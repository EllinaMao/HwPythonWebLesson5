from models.Film import Film
import copy

class FilmModel:
    
    def __init__(self):
        self._films: list[Film] = []
    
    def add_film(self, film: Film):
        self._films.append(film)

    def get_all(self) -> list[Film]:
        return copy.deepcopy(self._films)

    def get_by_id(self, film_id) -> Film | None:
        for film in self._films:
            if film.id == film_id:
                return copy.deepcopy(film)
        return None
