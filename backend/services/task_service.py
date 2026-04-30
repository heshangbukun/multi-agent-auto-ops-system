from core.scheduler import AgentScheduler

class TaskService:
    def create_task(self, task_name):
        scheduler = AgentScheduler()
        return scheduler.execute({"task_name": task_name})
