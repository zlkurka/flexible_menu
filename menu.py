from string import ascii_uppercase, ascii_letters

def menu(options: list | dict, menu_text: str, enter_option: str = "", show_definition: bool = False, enter_option_at_bottom: bool = False):

    # Acceptable list item types:
        # str
        # Enum child class
        # int
        # float
        # Custom class with __repr__ or __str__
    # List item types that would print but would be weird
        # array
        # tuple
        # dict
    # Multiple different types are acceptable!

    # Printing menu
    
    print(menu_text)

    if enter_option and not enter_option_at_bottom:
        print(f"Press [ENTER]: {enter_option}")

    option_letters = list(ascii_uppercase)

    for iter in range(len(options)):

        list_item = list(options)[iter]

        # iter = 26 (27th), len(option_letters) = 26
        if iter == len(option_letters):
            if all(letter == "Z" for letter in option_letters[-1]):
                option_letters.append("A" * (len(option_letters[-1]) + 1))
            else:
                letter_position_from_last_place = 1
                while True:
                    if option_letters[-1][-letter_position_from_last_place] == "Z":
                        letter_position_from_last_place += 1
                        continue
                    option_letters.append(option_letters[-1][:-letter_position_from_last_place] + ascii_uppercase[ascii_uppercase.index(option_letters[-1][-letter_position_from_last_place]) + 1] + "A" * (letter_position_from_last_place - 1))
                    break

        print(f"{option_letters[iter]}) {str(list_item).capitalize()}", end="")
        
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

        if selection not in list(option_letters):
            print('Invalid input! Enter only the letter corresponding to your selection.')
            continue
        
        elif list(option_letters).index(selection) > len(options) - 1:
            print('Invalid input! This letter does not correspond to an option.')
            continue
        
        return list(options)[list(option_letters).index(selection)]

def test():

    while True: 
        match menu(options=["List (animals)", "Dictionary (animals)", "All ASCII letters (list)", "27 numbers (up until AA)", "703 numbers (up until AAA)"], menu_text="Select what type of iterable to use in the menu function"):
            case "List (animals)":
                options_selected = [
                    "Squid",
                    "Horse",
                    "Giraffe",
                    "Dodo",
                ]
            case "Dictionary (animals)":
                options_selected = {
                    "Squid": "Water",
                    "Horse": "Land",
                    "Giraffe": "Land",
                    "Monarch": "Sky",
                }
            case "All ASCII letters (list)":
                options_selected = list(ascii_letters)
            case "27 numbers (up until AA)":
                options_selected = list(range(1, 28))
            case "703 numbers (up until AAA)":
                            options_selected = list(range(1, 704))
            case _:
                options_selected = []

        if menu(options=options_selected, menu_text="Select your option", enter_option="Return to options selection", show_definition=True, enter_option_at_bottom=True) != "Return to options selection":
            break
    
if __name__ == "__main__":
    test()