
from functools import wraps


def MenuItemDecorator(func):
    '''A decorator for menu items that checks if the selected menu item is within the valid range.'''
    @wraps(func)
    def wrapper(menu_options: dict, *args, **kwargs):

        result = func(menu_options, *args, **kwargs)

        start_item_number = min(menu_options.keys())
        last_item_number = max(menu_options.keys())

        if start_item_number <= result <= last_item_number:
            return result
        else:
            raise ValueError(f"Invalid menu item selected. Please select a number between {start_item_number} and {last_item_number}.")

    return wrapper