from memory import remember, recall

def log_study(hours):
    data = recall("study_log") or []
    data.append(hours)
    remember("study_log", data)
    return f"Logged {hours} study hours."

def weekly_report():
    data = recall("study_log") or []
    total = sum(data)
    return f"You studied {total} hours this week. Stay consistent."