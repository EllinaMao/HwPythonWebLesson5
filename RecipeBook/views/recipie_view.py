from shared.menu import menu
from models.recipe_model import RecipeModel
from models.recipe import Recipe
from templates_.recipe_detailed import RecipeListDetailed

class RecipeView:
    def __init__(self, model: RecipeModel):
        self.model = model

    def render(self, template: RecipeListDetailed):
        template.render(self.model.get_recipes())

    def get_new_recipe(self) -> Recipe:
        name = input("Enter recipe name: ")
        description = input("Enter recipe description: ")
        ingredients = [i.strip() for i in input("Enter ingredients (comma-separated): ").split(",")]
        instructions = input("Enter cooking instructions: ")
        return Recipe(name, description, ingredients, instructions)

    def get_recipe_id(self, action: str = "select") -> str:
        return input(f"Enter recipe ID to {action}: ")

    def ask_what_to_edit(self) -> int:
        options = {
            1: "Name",
            2: "Description",
            3: "Ingredients",
            4: "Instructions"
        }
        return menu(options)

    def get_updated_name(self) -> str:
        return input("New name: ")

    def get_updated_description(self) -> str:
        return input("New description: ")

    def get_updated_ingredients(self) -> list:
        return [i.strip() for i in input("New ingredients (comma-separated): ").split(",")]

    def get_updated_instructions(self) -> str:
        return input("New instructions: ")

