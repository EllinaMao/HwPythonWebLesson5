from models.Film_model import FilmModel
from templates_.film_full_template import ActorFullTemplate


class ActorFullView:
    """Displays full information about every actor in every film."""

    def __init__(self, model: FilmModel):
        self._model = model
        self._template = ActorFullTemplate()

    def render(self):
        films = self._model.get_all()
        if not films:
            print("No films available.")
            return
        for film in films:
            print(f"\n  Actors in film «{film.title}»:")
            actors = film.actors
            if not actors:
                print("    (No actors)")
            for actor in actors:
                print(self._template.render(actor))
