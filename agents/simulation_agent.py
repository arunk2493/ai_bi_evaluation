from utils.llm_client import ask_gemini

class SimulationAgent:
    def run(self, query):
        prompt = f"Simulate scenario: {query}"
        return ask_gemini(prompt)
