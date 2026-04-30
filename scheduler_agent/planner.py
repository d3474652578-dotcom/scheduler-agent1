from datetime import datetime, timedelta

def generate_daily_plan(tasks, work_hours=8):
    plan = []
    current_time = datetime.now().replace(hour=9, minute=0, second=0)
    end_time = current_time + timedelta(hours=work_hours)

    for task in tasks:
        duration = timedelta(minutes=task["duration"])

        if current_time + duration > end_time:
            break

        plan.append({
            "task": task["title"],
            "start": current_time,
            "end": current_time + duration
        })

        current_time += duration

    return plan
