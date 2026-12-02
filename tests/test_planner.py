from agents.planner import create_plan

goal= "Reseach recent Top 3 AI development from last 7 dasys."

plan=create_plan(goal)

print("\n--- GENERATED PLAN---")

print(plan.model_dump_json(indent=2))