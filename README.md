# Flexible Menu

This is a simple, terminal-based menu function that is easy to use in many different terminal-based projects. Simply add the “menu.py” file to your project and import the function via `from menu import menu`. I hope you find it as helpful as I have! The menu display (I believe) as many options as lines of output your terminal can display, or 


---

## Interface

The menu will display as such:

`[Menu Text]`

`Press [ENTER]: [Related output, if enabled]`

`A) Item 1 [(Definition, if enabled)]`

`B) Item 2 [(Definition, if enabled)]`

`C) Item 3 [(Definition, if enabled)]`

To respond, input the corresponding letter (e.g., `A` or `a`)—or just press \[ENTER\] if an enter option is included, and the function will return the displayed string (e.g., `Item 1`).


___

## Customizing

To add an additional configuration—similar to the `show_definition` configuration—simply add the configuration to the `menu()` function’s arguments (e.g., `show_attribute: bool = False`) and replace the example comment with your own configuration.