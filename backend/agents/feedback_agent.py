from agents.base_agent import BaseAgent

class FeedbackAgent(BaseAgent):
    def run(self, payload):
        return {"stage": "feedback", "result": "执行反馈完成"}
