from expense import Expense
from shared.try_catch import try_catch_improved

class Model:
    '''Model class responsible for managing a list of expenses, providing methods to add, delete, and retrieve expenses.'''

    def __init__(self):
        self.expenses = []
    
    @try_catch_improved(exceptions=(ValueError,), default_return=False)
    def add_expense(self, expense:Expense):
        '''Adds a new expense to the model.
        Args:
            expense (Expense): The expense object to be added.
        Returns:
            bool: True if the expense was added successfully, False if an error occurred.
        '''
        if not isinstance(expense, Expense):
            raise ValueError("Invalid expense object")
        if expense.id in [e.id for e in self.expenses]:
            raise IndexError("Expense with this ID already exists")
        self.expenses.append(expense)
        return True

    @try_catch_improved(exceptions=(ValueError,), default_return=None)
    def get_expense(self, id)->Expense:
        '''Retrieves an expense by its unique ID.
        Args:
            id (guid.UUID): The unique identifier of the expense to retrieve.
        Returns:
            Expense: The expense object with the specified ID, or None if not found.
        '''
        if len(self.expenses) < 1: 
            raise ValueError("No expenses found")
        for i in self.expenses:
            if i.id == id:
                return i
        return None
    
    @try_catch_improved(exceptions=(ValueError,), default_return=False)
    def delete_expense(self, id):
        '''Deletes an expense by its unique ID.
        Args:
            id (guid.UUID): The unique identifier of the expense to delete.
        Returns:
            bool: True if the expense was deleted successfully, False if an error occurred or if the expense was not found.
        '''
        _expense = self.get_expense(id)
        if not _expense: 
            raise ValueError("Expense not found")
        self.expenses.remove(_expense)
        return True
    
    def get_all_expenses(self):
        '''Retrieves a list of all expenses.
        Returns:
            list: A list of all expense objects currently stored in the model.
        '''
        return self.expenses
    
    def get_total_expenses(self):
        '''Calculates the total amount of all expenses.
        Returns:
            float: The sum of the amounts of all expenses in the model.
        '''
        return sum(expense.amount for expense in self.expenses)
    
