from utils.llm_client import ask_gemini

class DiagnosticAgent:
    def run(self, query):
        prompt = f"Explain root causes: {query}"
        return ask_gemini(prompt)
