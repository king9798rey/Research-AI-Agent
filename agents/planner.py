from agents.llm import get_llm
from agents.schema import Plan

def create_plan(goal: str)-> Plan:
    if not goal.strip():
        raise ValueError("Goal cannot be empty")
    llm=get_llm()

    structured_llm=llm.with_structured_output(Plan)

    prompt=f"""
    You are an intelligent AI task planner.
    Your job is to break the user's goal into smaller, logical and executable tasks.
    
    User Goal: {goal}
    
    Available tools:
    1. web_search - Search information on the internet.
    2. web_reader - Read and extract information from URLs.
    3. calculator - Perform mathematical calculations.
    4. lmm - Analyze, compare and summarize information.
    
    Instruction:
    -Understand the user's goal.
    -divide it into sequential tasks.
    -Select the most suitable tool for each tasks.
    -Clearly describe each task's problem statement.
    -Define the expected output of each task.
    -Assign unique sequential task IDs.
    -Do not create unnecessary tasks.
    -Make sure the tasks together fulfill the user's goal.
    -Every task must include an input field.
    -The input field must contain the exact input required by the selected tool.
    -For web_search, provide a search query.
    -For calculator, provide a mathematical expression.
    -For web_reader, use a URL obtained from a previous web_search task.
    -Do not invent URLs.
    -If a URL is not available yet, do not create a web_reader task that requires it.
    
    Return the plan using the required structure.
    
    Important:
    The tool field must contain exactly one of these values: web_search, web_reader, calculator, llm.
    Do not use any other tool name."""

    plan=structured_llm.invoke(prompt)

    return plan