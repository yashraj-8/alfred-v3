from core.planner import create_plan
from core.personality import evolve_personality
from agents.research_agent import research_mode
from agents.growth_agent import process_growth
from agents.automation_agent import automate
from services.ollama_service import generate_response

class AlfredController:

    def __init__(self):
        self.mode = "assistant"

    def route(self, cmd):

        if cmd.startswith("research"):
            return research_mode(cmd)

        if cmd.startswith("goal"):
            return create_plan(cmd)

        if cmd.startswith("growth"):
            return process_growth(cmd)

        if cmd.startswith("auto"):
            return automate(cmd)

        return generate_response(cmd)

    def evolve(self):
        evolve_personality()