from collections import defaultdict

def generate_daily_report(plan):
    report = "📊 今日完成情况\n\n"

    for item in plan:
        report += f"- {item['task']} ({item['start'].strftime('%H:%M')} - {item['end'].strftime('%H:%M')})\n"

    return report

def generate_weekly_report(history):
    stats = defaultdict(int)

    for day in history:
        for task in day:
            stats["total_tasks"] += 1
            stats["total_time"] += (task["end"] - task["start"]).seconds / 60

    report = "📅 周报\n\n"
    report += f"完成任务数: {stats['total_tasks']}\n"
    report += f"总投入时间: {stats['total_time']} 分钟\n"

    return report
