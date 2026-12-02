from agents.llm import get_llm
import json

def generate_report(goal: str, task_results: list, errors: list = None):
    if not goal.strip():
        raise ValueError("Research goal cannot be empty")

    if not task_results:
        raise ValueError("No research results available")

    if errors is None:
        errors = []

    results_data = json.dumps(
        task_results,
        indent=2,
        ensure_ascii=False,
        default=str
    )
    
    llm=get_llm()

    prompt = f"""
    You are a professional AI research analyst.

    Research Goal:
    {goal}

    Research Results:
    {results_data}

    Execution Errors:
    {errors}

    Your task is to create a structured research report.

    Follow this structure:

    1. Research Objective
    2. Executive Summary
    3. Key Findings
    4. Detailed Analysis
    5. Sources and References
    6. Conclusion

Instructions:
- Use only the information provided in research results.
- Do not invent facts, statistics, or URLs.
- Mention when information is unavailable.
- Keep the report clear and professional.
- Preserve relevant source URLs.
- Mention execution errors if they affected the research.
- Write the report in Markdown format.
"""

    response=llm.invoke(prompt)
    return response.content
