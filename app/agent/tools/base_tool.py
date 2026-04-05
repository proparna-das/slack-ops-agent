class OpsBotTool:
    def __init__(self):
        self.name = ""
        self.description = ""

    def run(self, query: str) -> str:
        print(f"[TOOL] {self.name} called")
        return self.execute(query)

    def execute(self, query: str) -> str:
        raise NotImplementedError("Tool must implement execute()")