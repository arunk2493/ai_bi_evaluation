from utils.llm_client import ask_gemini

class KPIAgent:
    def run(self, query):
        prompt = f"Return ONLY the KPI value for: {query}"
        return ask_gemini(prompt)
