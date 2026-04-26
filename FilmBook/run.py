import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)

from models.Actor import Actor
from models.Film import Film
from models.Film_model import FilmModel
from views.film_view import FilmFullView, FilmShortView
from views.actor_view import ActorFullView
from shared.decorate import line

def main():
    our_actors = [
        Actor("Носок серьезній", "Большой дядя"),
        Actor("Розовый тапок", "Брат, всегда правый"),
        Actor("Какой то парень", "Он стоял слева"),
    ]
    film1 = Film(
        title="Запуск в космос",
        genre="Комедия",
        director="Сын маминой подруги",
        year=2010,
        studio="Bros",
        duration_min=148,
        actors=our_actors,
    )

    model = FilmModel()
    model.add_film(film1)

    FilmShortView(model).render()

    line("full info about films")
    FilmFullView(model).render()

    line("full info about actors")
    ActorFullView(model).render()


if __name__ == "__main__":
    main()
