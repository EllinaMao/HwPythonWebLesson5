import sys
import os
current_dir = os.path.dirname(os.path.abspath(__file__))
parent_dir = os.path.dirname(current_dir)
if parent_dir not in sys.path:
    sys.path.append(parent_dir)


'''
1) Створіть застосунок, який дозволяє вести облік витрат. Даний застосунок має реалізовувати патерн MVC.
   Функціонал:

- Можливість додати нову витрату
- Видалення існуючої витрати за id
- Запит списку витрат
- Виведення загальної суми витрат
'''
from model import Model
from view import View
from controller import Controller


def main():
    model = Model()
    view = View()
    controller = Controller(model, view)
    while True:
        try:
            menu_item = view.show_menu()
            if menu_item == 0:
                print("Exiting the application. Goodbye!")
                break
            elif menu_item == 1:
                controller.action_create_expense()
            elif menu_item == 2:
                controller.action_delete_expense()
            elif menu_item == 3:
                controller.action_show_expenses()
            elif menu_item == 4:
                controller.action_show_total_expenses()
        except ValueError as e:
            view.show_message(str(e))
            

if __name__ == "__main__":
    main()





