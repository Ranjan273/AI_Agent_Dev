from openai import OpenAI
from dotenv import load_dotenv
import os
from tools import (get_current_datetime,roll_dice,generate_password)
from tool_manager import execute_tool 

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("         My AI Assistant          ")
print("="*40)

roles = {
    "1": "You are a friendly school teacher. Explain every concept using simple language and real-life examples.",

    "2": "You are a senior Python developer. Explain programming concepts clearly and always include Python examples.",

    "3": "You are an experienced travel guide. Recommend places, food, transportation and travel tips.",

    "4": "You are a motivational coach. Encourage the user and give practical advice with a positive attitude.",

    "5": "You are a professional interviewer. Ask one interview question at a time and provide feedback after each answer."
}

print("\nChoose Your Assistant\n")

print("1. Teacher")
print("2. Python Expert")
print("3. Travel Guide")
print("4. Motivational Coach")
print("5. Interviewer")

choice = input("\nEnter your choice : ")

messages = [
    {
        "role": "system",
        "content": roles.get(
            choice,
            "You are a helpful AI assistant."
        )
    }
]


while True:
    user_input = input("\n you : ")

    """if "time" in user_input.lower():
        print("\nAI : ",get_current_datetime())
        continue
    if "dice" in user_input.lower():
        print("\nAI : You rolled ",roll_dice())
        continue
    if "password" in user_input.lower():
        print("\n AI : ",generate_password())
        continue"""

    tool_result = execute_tool(user_input)
    if tool_result:
        print("\n AI : ",tool_result)
        continue
    messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )
    if user_input.lower() == "quit":
        print("\n AI : Good Bye: Have a great day")
        break

    # --- EVERYTHING BELOW MUST BE INSIDE THE WHILE LOOP ---
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=messages
    )   

    ai_reply =response.choices[0].message.content
    print("\n AI : ",ai_reply)

    messages.append(
        {
            "role":"assistant",
            "content": ai_reply
        }
    )
    """ print("\n ------------Conversation History----------------")
    for message in messages:
        #print(message)
        print(f"{message['role'].title()}:{message['content']}")
    
    print("\n-------------------------------------------------")  """

