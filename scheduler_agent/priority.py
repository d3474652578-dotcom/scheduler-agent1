from datetime import datetime

def calculate_priority(task):
    now = datetime.now()
    time_left = (task["deadline"] - now).total_seconds() / 3600

    urgency = max(0, 10 - time_left)
    importance = task["importance"] * 2

    score = urgency + importance
    return score

def sort_tasks(tasks):
    return sorted(tasks, key=calculate_priority, reverse=True)
