import json
from utils.llm_client import ask_gemini

class PersonaAgent:
    def run(self, persona, query):
        prompt = f"Answer as {persona['role']} with access={persona['access']}:\n{query}"
        return ask_gemini(prompt)
