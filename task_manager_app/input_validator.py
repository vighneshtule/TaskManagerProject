import re

def validate_string_input(prompt, required=True):
    while True:
        val = input(prompt).strip()
        if not val:
            if required:
                print("Input cannot be empty. Please try again.")
                # We could loop, but requirements expect validation error output for required inputs sometimes
                # Actually, some tasks say 'Task creation failed.' if empty input to exit to main menu.
                # Let's break return None if required and empty. This ensures we stop creating tasks abruptly on error.
                return None
            return ""
        return val

def validate_numeric_input(prompt):
    val = input(prompt).strip()
    if not val:
        # User left it blank during an update sequence perhaps, but for typical numeric select this fails
        return None
    try:
        return int(val)
    except ValueError:
        print("Invalid input. Please enter a number.")
        return None

def validate_priority_input(prompt, required=True):
    val = input(prompt).strip()
    if not required and not val:
        return ""
        
    valid_priorities = ["High", "Medium", "Low"]
    if val.capitalize() in valid_priorities:
        return val.capitalize()
        
    print("Invalid priority. Please enter High, Medium, or Low.")
    return None
