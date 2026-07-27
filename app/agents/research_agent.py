from app.services.tavily_service import TavilyService


class ResearchAgent:

    def __init__(self):
        self.search_service = TavilyService()

    def research(self, topic):

        return self.search_service.search(topic)