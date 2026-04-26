
from model import Model
from view import View

class Controller():
    
    def __init__(self, Model:Model, View:View):
        self.model = Model
        self.view = View
    
    def action_create_expense(self):
        expense = self.view.create_expense()
        if self.model.add_expense(expense):
            self.view.show_message("Expense added successfully!")
        else:
            self.view.show_message("Failed to add expense.")
    
    def action_delete_expense(self):
        try:
            expense_id = self.view.delete_expense()
            if self.model.delete_expense(expense_id):
                self.view.show_message("Expense deleted successfully!")
            else:
                self.view.show_message("Failed to delete expense.")
        except ValueError as e:
            self.view.show_message(str(e))

    def action_show_expenses(self):
        expenses = self.model.get_all_expenses()
        if expenses:
            self.view.show_expenses(expenses)
        else:
            self.view.show_message("No expenses found.")
    
    def action_show_total_expenses(self):
        total = self.model.get_total_expenses()
        self.view.show_total_expenses(total)
