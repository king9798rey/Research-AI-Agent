from agents.planner import create_plan
from agents.executor import execute_plan


goal = "Research the latest developments in Generative AI."

# Step 1: Generate plan
plan = create_plan(goal)

print("\n--- GENERATED PLAN ---")
print(plan.model_dump_json(indent=2))


# Step 2: Execute plan
result = execute_plan(plan)

print("\n--- TASK RESULTS ---")

for task in result["task_results"]:
    print("\nTask ID:", task.get("task_id"))
    print("Tool:", task.get("tool"))
    print("Status:", task.get("status"))

print("\n--- ERRORS ---")
print(result["errors"])
