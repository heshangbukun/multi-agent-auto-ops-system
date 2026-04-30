from agents.base_agent import BaseAgent

class ContentAgent(BaseAgent):
    def run(self, payload):
        return {"stage": "content", "result": "内容生成完成"}
