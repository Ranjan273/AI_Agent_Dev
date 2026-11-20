from tools import (get_current_datetime,roll_dice,generate_password)

def execute_tool(user_input):
    text =user_input.lower()
    if "time" in text or "clock" in text:
        return get_current_datetime()
    if "dice" in text or "die" in text:
        return f"you rolled {roll_dice()}"
    if "password" in text:
        return generate_password()
    return None  