
from functools import wraps, update_wrapper
from colorama import Fore, Style
from types import MethodType


def try_catch(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"{Fore.RED}Error: {e}")
    return wrapper


def try_catch_advanced(exceptions=(Exception,), default_return=None):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except exceptions as e:
                print(f"{Fore.RED}Error in {func.__name__}: {e}{Style.RESET_ALL}")
                return default_return
        return wrapper
    return decorator


def try_catch_improved(exceptions=(Exception,), default_return=None):
    '''A decorator factory that wraps a method in a try-except block, 
    allowing for customizable exception handling and default return values.
    '''
    class DecoratorDescriptor:
        def __init__(self, func):
            self.func = func
            update_wrapper(self, func)

        def __get__(self, instance, owner):
            if instance is None:
                return self
            return MethodType(self, instance)

        def __call__(self, *args, **kwargs):
            try:
                return self.func(*args, **kwargs)
            except exceptions as e:
                print(f"{Fore.RED} [ERROR] {e}{Style.RESET_ALL}")
                return default_return
                
    return DecoratorDescriptor