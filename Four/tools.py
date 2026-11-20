from datetime import datetime
import random
import secrets
import string

def generate_password(length=12):
    characters =(string.ascii_letters +string.digits+string.punctuation)
    password = ""
    for _ in range(length):
        password += secrets.choice(characters)
    return password
        
def roll_dice():
    return random.randint(1,6)

def get_current_datetime():
    return datetime.now().strftime("%d-%m-%y %I:%M:%S %p")

