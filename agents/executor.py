
from tools.web_search import web_search
from tools.web_reader import web_reader
from tools.calculator import calculator


# Available tools
tool_registry = {
    "web_search": web_search,
    "web_reader": web_reader,
    "calculator": calculator
}


def extract_urls(previous_results: list):
    """
    Extract URLs from previous web_search results.
    """

    urls = []

    for previous_task in reversed(previous_results):

        if previous_task.get("status") != "success":
            continue

        if previous_task.get("tool") != "web_search":
            continue

        output = previous_task.get("output", {})

        if not isinstance(output, dict):
            continue

        search_results = output.get("results", [])

        for item in search_results:
            url = item.get("url")

            if url and url not in urls:
                urls.append(url)

    return urls[:3]


def execute_task(task: dict, previous_results: list = None):
    """
    Execute a single task using the selected tool.
    """

    if previous_results is None:
        previous_results = []

    tool_name = task.get("tool")
    task_input = task.get("input", "")

    if tool_name not in tool_registry:
        raise ValueError(f"Unknown tool: {tool_name}")

    if not isinstance(task_input, str) or not task_input.strip():
        raise ValueError("Task input cannot be empty")

    # Select the tool
    tool_function = tool_registry[tool_name]

    # Special handling for web_reader
    if tool_name == "web_reader":

        # Check if input is already a URL
        if task_input.startswith(("http://", "https://")):
            urls = [task_input]

        else:
            # Extract URLs from previous search results
            urls = extract_urls(previous_results)

        if not urls:
            raise ValueError(
                "No URLs available from previous web_search results"
            )

        # Read the selected webpages
        output = []

        for url in urls:
            try:
                content = web_reader(url)

                output.append({
                    "url": url,
                    "content": content
                })

            except Exception as error:
                output.append({
                    "url": url,
                    "error": str(error)
                })

        if not any("content" in item for item in output):
            raise RuntimeError("Failed to read all selected webpages")

    else:
        # Execute other tools normally
        output = tool_function(task_input)

    return {
        "task_id": task.get("task_id"),
        "tool": tool_name,
        "input": task_input,
        "output": output,
        "status": "success"
    }


def execute_plan(plan, previous_results: list = None):
    """
    Execute all tasks in a plan sequentially.
    """

    if previous_results is None:
        previous_results = []

    task_results = previous_results.copy()
    errors = []

    # Get tasks from Pydantic Plan or dictionary
    if hasattr(plan, "tasks"):
        tasks = plan.tasks
    else:
        tasks = plan.get("tasks", [])

    for task in tasks:

        # Convert Pydantic Task into dictionary
        if hasattr(task, "model_dump"):
            task = task.model_dump()

        try:
            result = execute_task(
                task=task,
                previous_results=task_results
            )

            task_results.append(result)

        except Exception as error:

            error_message = {
                "task_id": task.get("task_id"),
                "tool": task.get("tool"),
                "error": str(error)
            }

            errors.append(error_message)

            task_results.append({
                "task_id": task.get("task_id"),
                "tool": task.get("tool"),
                "input": task.get("input"),
                "error": str(error),
                "status": "failed"
            })

    return {
        "task_results": task_results,
        "errors": errors
    }
