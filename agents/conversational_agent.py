from utils.llm_client import ask_gemini

class ConversationalAgent:
    def run(self, query):
        return ask_gemini(query)
