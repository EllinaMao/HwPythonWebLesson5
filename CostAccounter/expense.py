import uuid6 as guid
from shared.timestamp import get_current_timestamp, get_readable_timestamp

class Expense:
    '''Entity class representing an expense with a unique ID, amount, description, and date.
    Attributes:
        id (guid.UUID): A unique identifier for the expense, generated using uuid7.
        amount (float): The amount of the expense.
        description (str): A brief description of the expense.
    '''
    __id : guid.UUID
    amount : float
    description : str
    date : int

    def __init__(self, amount:float = 0.0, description:str =""):
        self.__id = guid.uuid7()
        self.amount = amount
        self.description = description
        self.date = get_current_timestamp()

    @property
    def id(self):
        return self.__id
    
    def __str__(self):
        return f"ExpenseId: {self.id}\nAmount: {self.amount}\nDescription: {self.description}\nDate: {get_readable_timestamp(self.date)}"
    