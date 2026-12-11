import asyncio

from openai import OpenAI
from dotenv import load_dotenv
import os
from mcp_client import (connect, disconnect, discover_tools, execute_tool)

load_dotenv()

client = OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)


def build_tool_descriptions(tools):
    descriptions = ""
    for tool in tools:
        descriptions += f"""Tool: {tool.name}
    Description: {tool.description}"""
    return descriptions

def planner(user_request,tools):
    tool_descriptions= build_tool_descriptions(
        tools
    )
    prompt =f""" You are an AI Planner.
             Available tools {tool_descriptions} 
            Instructions
            1.Select the best tool.
            2.Reply only with the tool name.
            3.Donot explain
            
            User Request {user_request}"""
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )
    tool_name=response.choices[0].message.content
    return tool_name.strip()

def generate_response(user_request,tool_result):
    prompt=f"""
               The User asked : {user_request}
               The tool returned  : {tool_result}
               Respond directly to the user in a natural ,conventional way.
               Use the tool result as the factual source.
               Transform raw tool output into a human -friendly answer.
               Donot simply copy raw values when a natural sentence would be better.
               Do not add information that is not needed to answer the request.
               Do not mention tools ,internal processing ,planning and reasoning .
               Keep the response concise
               """
    response = client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )
    return response.choices[0].message.content

async def main():
    client = await connect()  # Connect to MCP Server
    tools = await discover_tools(client)
    print()
    print("Available tools")
    print("-----------------------------------")
    for tool in tools: 
        print(tool.name)
    print()

    user_request = input("User:")
    tool_name = planner(
        user_request,
        tools
    )
    print()
    print(
        "Planner Selected : ",tool_name 
    )
    tool_result = await execute_tool(client,tool_name)

    final_answer = generate_response(user_request,tool_result)
    print()
    print(final_answer)

    await disconnect(client)
    tool_description = build_tool_descriptions(tools)


if __name__ == "__main__":
    asyncio.run(main())
            

