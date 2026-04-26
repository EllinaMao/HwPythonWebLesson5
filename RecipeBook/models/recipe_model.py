import json
import os

from models.recipe import Recipe
from pathlib import Path

_DEFAULT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data", "recipes.json")

class RecipeModel:
    __recipes: list[Recipe]

    def __init__(self, filename: str = _DEFAULT_FILE):
        self.__filename = filename
        self.__recipes = []
        if Path(filename).exists():
            self.load_recipes()

    def exit(self):
        self.save_recipes()

    def add_recipe(self, recipe: Recipe):
        self.__recipes.append(recipe)

    def get_recipes(self) -> list[Recipe]:
        return self.__recipes

    def _find_recipe(self, recipe_id: str) -> "Recipe | None":
        for recipe in self.__recipes:
            if str(recipe.id) == str(recipe_id):
                return recipe
        return None

    def update_name(self, recipe_id: str, name: str) -> bool:
        recipe = self._find_recipe(recipe_id)
        if recipe:
            recipe.name = name
            return True
        return False

    def update_description(self, recipe_id: str, description: str) -> bool:
        recipe = self._find_recipe(recipe_id)
        if recipe:
            recipe.description = description
            return True
        return False

    def update_ingredients(self, recipe_id: str, ingredients: list) -> bool:
        recipe = self._find_recipe(recipe_id)
        if recipe:
            recipe.ingredients = ingredients
            return True
        return False

    def update_instructions(self, recipe_id: str, instructions: str) -> bool:
        recipe = self._find_recipe(recipe_id)
        if recipe:
            recipe.instructions = instructions
            return True
        return False

    def delete_recipe(self, recipe_id: str) -> bool:
        for i, recipe in enumerate(self.__recipes):
            if str(recipe.id) == str(recipe_id):
                del self.__recipes[i]
                return True
        return False

    def load_recipes(self):
        with open(self.__filename, "r") as file:
            data = json.load(file)
            self.__recipes = [Recipe.from_dict(item) for item in data]

    def save_recipes(self):
        Path(self.__filename).parent.mkdir(parents=True, exist_ok=True)
        with open(self.__filename, "w") as file:
            json.dump([r.to_dict() for r in self.__recipes], file, indent=4, ensure_ascii=False)

