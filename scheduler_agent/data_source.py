from datetime import datetime, timedelta
import random

def get_tasks():
    now = datetime.now()
    tasks = []

    for i in range(50):
        task = {
            "id": i,
            "title": f"任务 {i}",
            "deadline": now + timedelta(hours=random.randint(1, 72)),
            "duration": random.randint(15, 120),
            "importance": random.randint(1, 5),
            "type": random.choice(["work", "personal"])
        }
        tasks.append(task)

    return tasks
