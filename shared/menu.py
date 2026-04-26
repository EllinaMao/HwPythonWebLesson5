from shared.menu_item_decorator import MenuItemDecorator

@MenuItemDecorator
def menu(menu_options: dict) -> int:
    for key, value in menu_options.items(): 
        print(f"{key}. {value}")

    start = min(menu_options.keys())
    end = max(menu_options.keys())
    return int(input(f"Select menu item, enter value {start}-{end}: "))
        