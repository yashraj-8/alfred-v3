from memory import remember, recall

def process_growth(cmd):

    if "log" in cmd:
        hours = int(cmd.split()[-1])
        data = recall("study_hours") or []
        data.append(hours)
        remember("study_hours", data)
        return f"Logged {hours} hours."

    if "report" in cmd:
        data = recall("study_hours") or []
        return f"Total study hours: {sum(data)}"

    return "Growth system active."