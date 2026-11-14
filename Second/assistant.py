from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("         My AI Assistant          ")
print("="*40)

messages = []

while True:
    user_input = input("\n you : ")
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
    print("\n ------------Conversation History----------------")
    for message in messages:
        #print(message)
        print(f"{message['role'].title()}:{message['content']}")
    
    print("\n-------------------------------------------------") 

