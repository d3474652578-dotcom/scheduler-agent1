import time

def send_notification(task):
    print(f"[提醒] 即将开始: {task['task']}")

def run_reminder(plan):
    for item in plan:
        send_notification(item)
        time.sleep(0.1)
