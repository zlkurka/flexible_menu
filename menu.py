from string import ascii_uppercase
from rich import print

def menu(options: list | dict, menu_text: str, enter_option: str = "", show_definition: bool = False, enter_option_at_bottom: bool = False):

    # Acceptable list item types:
        # str
        # Enum child class
        # int
        # float
        # Custom class or Enum with __repr__
    # List item types that would print but would be weird
        # array
        # tuple
        # dict
    # Multiple different types are acceptable!

    # Printing menu
    
    print(menu_text)

    if enter_option and not enter_option_at_bottom:
        print(f"Press [ENTER]: {enter_option}")

    for iter in range(len(options)):
        list_item = list(options)[iter]

        print(f"{ascii_uppercase[iter]}) {str(list_item).capitalize()}", end="")
        
        if show_definition and type(options) == dict:
            print(f" ({options.get(list_item)})", end="")

        # if show_attribute:
            # print(f", ({list_item.attribute})", end="")

        print()
        # Will print like "A) Squid"

    if enter_option and enter_option_at_bottom:
            print(f"Press [ENTER]: {enter_option}")

    # Taking input and translating to list item
    while True:

        selection = input().upper().strip()

        if selection == "" and enter_option:
            return enter_option

        if selection not in list(ascii_uppercase):
            print('Invalid input! Enter only the letter corresponding to your selection.')
            continue
        
        elif list(ascii_uppercase).index(selection) > len(options) - 1:
            print('Invalid input! This letter does not correspond to an option.')
            continue
        
        return list(options)[list(ascii_uppercase).index(selection)]

def test():

    while True: 
        match menu(options=["List", "Dictionary"], menu_text="Select what type of iterable to use in the menu function"):
            case "List":
                options_selected = [
                    "Squid",
                    "Horse",
                    "Giraffe",
                    "Dodo",
                ]
            case "Dictionary":
                options_selected = {
                    "Squid": "Water",
                    "Horse": "Land",
                    "Giraffe": "Land",
                    "Monarch": "Sky",
                }
            case _:
                options_selected = []

        if menu(options=options_selected, menu_text="Select your animal", enter_option="Return to options selection", show_definition=True, enter_option_at_bottom=True) != "Return to options selection":
            break
    
if __name__ == "__main__":
    test()