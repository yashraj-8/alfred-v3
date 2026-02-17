import datetime

def get_context():
    h = datetime.datetime.now().hour
    if h < 6: return "late night"
    if h < 12: return "morning"
    if h < 18: return "work mode"
    return "evening"