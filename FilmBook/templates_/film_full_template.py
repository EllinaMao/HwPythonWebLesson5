SEP = "-" * 20


class FilmFullTemplate:

    def render(self, film) -> str:
        actors_block = "\n".join(
            f"    - {a.name}  (Role: {a.role})" for a in film.actors
        ) or "    (No actors)"

        return (
            f"\n{SEP}\n"
            f"  Film title: {film.title}\n"
            f"{SEP}\n"
            f"  Genre      : {film.genre}\n"
            f"  Director   : {film.director}\n"
            f"  Year       : {film.year}\n"
            f"  Duration   : {film.duration_min} min\n"
            f"  Studio     : {film.studio}\n"
            f"  Actors:\n{actors_block}\n"
        )


class FilmShortTemplate:
    """Short film info template (title, year, genre)."""

    def render(self, film) -> str:
        return f"[{film.year}] {film.title}  |  Genre: {film.genre}"


class ActorFullTemplate:
    """Full actor info template."""

    def render(self, actor) -> str:
        return (
            f"\n{SEP}\n"
            f"  ACTOR: {actor.name}\n"
            f"  Role : {actor.role}\n"
            f"  ID   : {actor.id}\n"
        )

