from agent import SchedulerAgent

if __name__ == "__main__":
    agent = SchedulerAgent()

    for day in range(5):
        print(f"\n===== Day {day+1} =====")
        agent.run_daily_cycle()

    print("\n===== Weekly Summary =====")
    agent.run_weekly_summary()
