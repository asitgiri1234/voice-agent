class AgentController:
    def __init__(self, file_tool, code_tool, text_tool):
        self.file_tool = file_tool
        self.code_tool = code_tool
        self.text_tool = text_tool

    def handle_intent(self, intent_data: dict):
        intent = intent_data.get("intent")

        if intent == "create_file":
            return self.file_tool.create_file(intent_data)

        elif intent == "write_code":
            return self.code_tool.write_code(intent_data)

        elif intent == "summarize":
            return self.text_tool.summarize(intent_data)

        elif intent == "chat":
            return self.text_tool.chat(intent_data)

        else:
            return {"error": "Unknown intent"}