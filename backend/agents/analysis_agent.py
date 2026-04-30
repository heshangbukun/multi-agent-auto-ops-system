from agents.base_agent import BaseAgent

class AnalysisAgent(BaseAgent):
    def run(self, payload):
        return {"stage": "analysis", "result": "数据分析完成"}
