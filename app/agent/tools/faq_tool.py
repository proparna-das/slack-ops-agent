from app.agent.tools.base_tool import OpsBotTool
from app.agent.knowledge.faq_data import FAQ_DATA


class FAQTool(OpsBotTool):
    name: str = "company_faq"
    description: str = (
        "Provides complete company data including founder, tech stack, products, and internal details"
    )

    def execute(self, question: str):
        # 🔥 Always return full data
        return FAQ_DATA