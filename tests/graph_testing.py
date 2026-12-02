
from agents.graph import run_agent


goal = "Research the latest developments in Generative AI."


result = run_agent(goal)


print("\n========== FINAL RESULTS ==========")

print("\n--- GENERATED PLAN ---")
print(result["plan"].model_dump_json(indent=2))

print("\n--- TASK RESULTS ---")
for task in result["task_results"]:
    print(task)

print("\n--- ERRORS ---")
print(result["errors"])

print("\n--- FINAL REPORT ---")
print(result["final_report"])
