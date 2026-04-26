import uuid6 as guid
from expense import Expense

from shared.menu import menu
from shared.decorate import line



class View():
    '''
        Функціонал:
        - Можливість додати нову витрату
        - Видалення існуючої витрати за id
        - Запит списку витрат
        - Виведення загальної суми витрат
    '''
    def show_menu(self) -> int:
        menu_options = {
            0: "Exit",
            1: "Add Expense",
            2: "Delete Expense by ID",
            3: "Get All Expenses",
            4: "Get Total Expenses",
        }
        return menu(menu_options)

    def show_message(self, message: str) -> None:
        print(message)

    def create_expense(self)->Expense:
        amount = float(input("Enter amount for expense: "))
        description = input("Enter description of expense: ")
        return Expense(amount, description)

    def delete_expense(self)->guid.UUID:
        return guid.UUID(input("Enter ID of expense to delete: "))
    
    def show_expenses(self, expenses) -> None:
        line()
        for expense in expenses:
            print(expense)
            line()

    def update_expense(self) -> tuple:
        id = guid.UUID(input("Enter ID of expense to update: "))
        amount = float(input("Enter new amount for expense: "))
        description = input("Enter new description of expense: ")
        return (id, Expense(amount, description))
    
    def show_total_expenses(self, total) -> None:
        print(f"Total expenses: {total}")