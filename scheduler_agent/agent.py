from data_source import get_tasks
from priority import sort_tasks
from planner import generate_daily_plan
from reporter import generate_daily_report
from notifier import run_reminder

class SchedulerAgent:

    def __init__(self):
        self.history = []

    def run_daily_cycle(self):
        print("📥 获取任务...")
        tasks = get_tasks()

        print("⚖️ 计算优先级...")
        sorted_tasks = sort_tasks(tasks)

        print("📅 生成日程...")
        plan = generate_daily_plan(sorted_tasks)

        print("🔔 发送提醒...")
        run_reminder(plan)

        print("📝 生成日报...")
        report = generate_daily_report(plan)
        print(report)

        self.history.append(plan)

    def run_weekly_summary(self):
        from reporter import generate_weekly_report
        report = generate_weekly_report(self.history)
        print(report)
