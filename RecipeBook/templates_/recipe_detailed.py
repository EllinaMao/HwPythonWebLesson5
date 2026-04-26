from typing import List
from shared.decorate import line
from models.recipe import Recipe


class RecipeListDetailed:
    def render(self, recipe: List[Recipe]):
        if len(recipe) <= 0:
            print("No recipes found.")
            return
        line()
        for r in recipe:
            print(r)
            line()

