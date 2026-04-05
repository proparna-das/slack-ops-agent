from app.agent.tools.base_tool import OpsBotTool
from app.agent.knowledge.faq_data import FAQ_DATA


class FAQTool(OpsBotTool):
    def __init__(self):
        super().__init__()
        self.name = "company_faq"
        self.description = (
            "Answer questions about company, founder, repo, or tech stack"
        )

    def execute(self, question: str) -> str:
        q = question.lower()

        if "company" in q:
            return FAQ_DATA["company"]

        if "founder" in q:
            return FAQ_DATA["founder"]

        if "repo" in q or "github" in q:
            return FAQ_DATA["repo"]

        if "stack" in q or "tech" in q:
            return FAQ_DATA["stack"]

        return "No information available"