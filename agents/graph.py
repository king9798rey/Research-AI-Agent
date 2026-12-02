
from langgraph.graph import StateGraph, START, END

from agents.state import AgentState
from agents.planner import create_plan
from agents.executor import execute_plan
from agents.reporter import generate_report



#NODE 1: PLANNER
def planner_node(state: AgentState):

    print("\n--- PLANNER NODE ---")

    goal = state["goal"]

    plan = create_plan(goal)

    print("\nGenerated Plan:")
    print(plan.model_dump_json(indent=2))

    return {
        "plan": plan,
        "task_results": [],
        "errors": []
    }


#NODE 2: EXECUTOR

def executor_node(state: AgentState):

    print("\n--- EXECUTOR NODE ---")

    plan = state["plan"]

    execution_result = execute_plan(
        plan=plan,
        previous_results=state.get("task_results", [])
    )

    task_results = execution_result["task_results"]
    errors = execution_result["errors"]

    print("\nExecution Completed")

    print("Total Tasks:", len(task_results))
    print("Failed Tasks:", len(errors))

    return {
        "task_results": task_results,
        "errors": errors
    }

#NODE 3: REPORTER
def reporter_node(state: AgentState):

    print("\n--- REPORTER NODE ---")

    goal = state["goal"]
    task_results = state["task_results"]
    errors = state["errors"]

    report = generate_report(
        goal=goal,
        task_results=task_results,
        errors=errors
    )

    print("\nReport Generated Successfully")

    return {
        "final_report": report
    }



#BUILD LANGGRAPH WORKFLOW
def build_graph():

    workflow = StateGraph(AgentState)

    #Register nodes
    workflow.add_node("planner", planner_node)
    workflow.add_node("executor", executor_node)
    workflow.add_node("reporter", reporter_node)

    #Define workflow sequence
    workflow.add_edge(START, "planner")
    workflow.add_edge("planner", "executor")
    workflow.add_edge("executor", "reporter")
    workflow.add_edge("reporter", END)

    #Compile graph
    app = workflow.compile()

    return app

#RUN RESEARCH AGENT
def run_agent(goal: str):

    if not goal or not goal.strip():
        raise ValueError("Research goal cannot be empty")

    app = build_graph()

    initial_state = {
        "goal": goal,
        "plan": None,
        "current_task_index": 0,
        "task_results": [],
        "errors": [],
        "final_report": ""
    }

    final_state = app.invoke(initial_state)

    return final_state
