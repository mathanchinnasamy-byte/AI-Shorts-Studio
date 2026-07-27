from tavily import TavilyClient

from app.core.config import TAVILY_API_KEY


class TavilyService:

    def __init__(self):
        self.client = TavilyClient(api_key=TAVILY_API_KEY)

    def search(self, topic):

        result = self.client.search(
            query=topic,
            search_depth="advanced",
            max_results=5
        )

        return result