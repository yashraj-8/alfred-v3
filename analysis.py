from memory import recall, remember
from datetime import date

def daily_analysis():
    conversations = recall("conversation")
    emotions = recall("emotion")

    focus = sum(1 for e in emotions if e["value"] == "focused")
    stress = sum(1 for e in emotions if e["value"] == "stressed")

    summary = {
        "date": str(date.today()),
        "commands": len(conversations),
        "focus_sessions": focus,
        "stress_events": stress
    }

    remember("daily_analysis", summary)
    return summary