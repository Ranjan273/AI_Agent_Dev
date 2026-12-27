from openai import OpenAI
from dotenv import load_dotenv
import os


load_dotenv()
client =OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

def build_tool_descriptions(tools):
    descriptions =""
    for tool in tools:
        descriptions += f"""
                        Tool:{tool.name}
                        description:{tool.description}
                        ----------------------------"""
    return descriptions

def planner(state,tools):
    tool_descriptions= build_tool_descriptions(tools)
    prompt = f"""
              You are an AI Planner
              Your job is to decide only the next action.
              Your responsibility is to select the next action.
              User Request: {state["user_request"]}
              COMPLETED ACTIONS:{state["actions"]}
              Previous Observations:{state["observations"]}
              Available Tools:{tool_descriptions}
              Rules:
              1.Choose only one next Action.
              2.Never repeat an action that has already been completed
              3.Use the observations to decide what is still required
              4.If the user's request has been completely satisfied ,return FINISH
              5.Return only the tool name or Finish
              6.Donot explain your answer
              7.If multiple tasks are requested, complete all of them.
              8.Check previous actions and observations before selecting.
              9. Never select FINISH while requested tasks remain incomplete.
              10. Select FINISH only when all requested tasks are completed.
              Return only one tool name or FINISH.
              Do not provide explanations.
              Next Action: 
              """
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
           {
               "role":"system",
                "content": "You are an AI agent planner. Follow the instructions and select the next action."
           },
           {
            "role":"user",
            "content":prompt
           }
        ],temperature=0
    )
    valid_actions = [tool.name for tool in tools] + ["FINISH"]

    action = response.choices[0].message.content.strip()

    if action not in valid_actions:
         raise ValueError(f"Invalid planner action: {action}")

    return action
    ##return response.choices[0].message.content.strip()   