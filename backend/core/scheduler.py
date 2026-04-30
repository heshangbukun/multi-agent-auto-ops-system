from agents.crawler_agent import CrawlerAgent
from agents.analysis_agent import AnalysisAgent
from agents.content_agent import ContentAgent
from agents.feedback_agent import FeedbackAgent
from core.feishu_notify import send_feishu_message

class AgentScheduler:
    def __init__(self):
        self.pipeline = [
            CrawlerAgent(),
            AnalysisAgent(),
            ContentAgent(),
            FeedbackAgent()
        ]

    def execute(self, payload):
        result = []
        for agent in self.pipeline:
            result.append(agent.run(payload))
        send_feishu_message("任务执行完成")
        return result
