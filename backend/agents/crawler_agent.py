from agents.base_agent import BaseAgent

class CrawlerAgent(BaseAgent):
    def run(self, payload):
        return {"stage": "crawler", "result": "行业信息采集完成"}
