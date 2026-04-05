class BaseLLM:
    def generate(self, messages, tools=None):
        raise NotImplementedError()

    def extract_tool_calls(self, response):
        raise NotImplementedError()