from langchain.tools import BaseTool

class OpsBotTool(BaseTool):
    name: str
    description: str

    def _run(self, *args, **kwargs):
        raise NotImplementedError("Tool must implement _run method")

    async def _arun(self, *args, **kwargs):
        raise NotImplementedError("Async not implemented")