#from state import (create_state,add_action,record_observation,next_step,can_continue,finish)
from state import (
    create_initial_state,
    add_action,
    record_observation
)

"""async def run_agent_loop(user_request,planner,execute_action,format_answer,tools,client):
    state = create_state(user_request)
    while can_continue(state):
        action=planner(state,tools)
        print("Planner Selected :",action)
        if action=="FINISH":
            answer = format_answer(state)
            finish(state,answer)
            break

    observation = await execute_action(action,state,client)
    add_action(state,action)
    record_observation(state,action,observation)
    next_step(state)
    return state    """

async def run_agent_loop(
    user_request,
    planner,
    execute_action,
    format_answer,
    tools,
    client
):
    state = create_initial_state(user_request)

    while state["current_step"] < state["max_steps"]:

        #action = await planner(state, tools)
        action = planner(state, tools)

        print(f"Planner Selected: {action}")

        # Check FINISH before executing an MCP tool
        if action.strip().upper() == "FINISH":
            state["finished"] = True
            break

        observation = await execute_action(action, state, client)

        record_observation(state, action, observation)
        add_action(state, action)

        state["current_step"] += 1

    answer = format_answer(state)
    state["final_answer"] = answer

    return state