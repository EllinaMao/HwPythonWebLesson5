from models.Film_model import FilmModel
from templates_.film_full_template import FilmFullTemplate, FilmShortTemplate
from shared.decorate import line

class FilmFullView:

    def __init__(self, model: FilmModel):
        self._model = model
        self._template = FilmFullTemplate()

    def render(self):
        films = self._model.get_all()
        if not films:
            print("No films available.")
            return
        for film in films:
            print(self._template.render(film))


class FilmShortView:

    def __init__(self, model: FilmModel):
        self._model = model
        self._template = FilmShortTemplate()

    def render(self):
        films = self._model.get_all()
        if not films:
            print("No films available.")
            return
        line("list of films")
        for film in films:
            print(self._template.render(film))
        print()
