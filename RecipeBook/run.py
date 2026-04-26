'''
2) Створіть застосунок "Книга рецептів", який дозволяє виконувати наступні операції:

- Додавання рецепта: Користувач може додати новий рецепт у книгу, вказавши назву, опис, список інгредієнтів та інструкцію з приготування.
- Видалення рецепта: Користувач може видалити рецепт за його ідентифікатором.
- Редагування рецепта: Користувач може редагувати рецепт, змінюючи назву, опис, інгредієнти та інструкцію.
- Збереження рецептів: Рецепти зберігаються у JSON-файлі, щоб інформація зберігалася між запусками застосунку.

Шаблони:

1. Список усіх страв
2. Шаблон, що відображає весь рецепт

Під час запуску застосунку необхідно завантажувати всі рецепти
ВИКОРИСТОВУВАТИ MVT

'''

import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)



from models.recipe_model import RecipeModel
from views.recipie_view import RecipeView
from templates_.recipe_detailed import RecipeListDetailed
from views.show_menu import show_menu





# booksModel = BookModel()
# bookView = BooksView(booksModel)

# detailedList = BookListDetailed()
# booksList = BookListNames()

# while True:
#     result = show_menu()
    
#     match result:
#         case 1:
#             bookView.model.add_book(create_book())
#         case 2: 
#             bookView.render(detailedList)
#         case 3: 
#             bookView.render(booksList)
#         case 4:
#             print("Exit")
#             break
#         case _:
#             print("Wrong menu item. Try again...")


def main():
    recipe_model = RecipeModel()
    view = RecipeView(recipe_model)
    detailedList = RecipeListDetailed()

    while True:
        try:
            result = show_menu()
            match result:
                case 0:
                    recipe_model.exit()
                    print("Exit")
                    break
                case 1:
                    recipe = view.get_new_recipe()
                    recipe_model.add_recipe(recipe)
                    print("Recipe added.")
                case 2:
                    recipe_id = view.get_recipe_id("delete")
                    if recipe_model.delete_recipe(recipe_id):
                        print("Recipe deleted.")
                    else:
                        print("Recipe not found.")
                case 3:
                    recipe_id = view.get_recipe_id("edit")
                    field = view.ask_what_to_edit()
                    match field:
                        case 1:
                            ok = recipe_model.update_name(recipe_id, view.get_updated_name())
                        case 2:
                            ok = recipe_model.update_description(recipe_id, view.get_updated_description())
                        case 3:
                            ok = recipe_model.update_ingredients(recipe_id, view.get_updated_ingredients())
                        case 4:
                            ok = recipe_model.update_instructions(recipe_id, view.get_updated_instructions())
                        case _:
                            print("Invalid choice.")
                            ok = False
                    if ok:
                        print("Recipe updated.")
                    else:
                        print("Recipe not found.")
                case 4:
                    view.render(detailedList)
                case 5:
                    recipe_model.save_recipes()
                    print("Recipes saved.")
                case _:
                    print("Wrong menu item. Try again...")

        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()


