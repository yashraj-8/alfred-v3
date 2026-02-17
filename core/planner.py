import json
import os

GOAL_FILE = "data/goals.json"

def load_goals():
    if not os.path.exists("data"):
        os.makedirs("data")

    if not os.path.exists(GOAL_FILE):
        with open(GOAL_FILE, "w") as f:
            json.dump([], f)

    with open(GOAL_FILE, "r") as f:
        return json.load(f)

def save_goals(goals):
    with open(GOAL_FILE, "w") as f:
        json.dump(goals, f, indent=2)

def create_plan(goal_text):

    goals = load_goals()

    goal = {
        "goal": goal_text,
        "status": "active",
        "progress": 0
    }

    goals.append(goal)
    save_goals(goals)

    return f"Strategic objective registered: {goal_text}"