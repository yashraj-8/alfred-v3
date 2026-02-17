from brain import think

def route_command(cmd):

    if cmd.startswith("analyze"):
        return "Analysis module coming soon."

    if cmd.startswith("dashboard"):
        return "Launching dashboard..."

    return think(cmd)