def test_persona_access_control(agents, personas):
    from agents.persona_agent import PersonaAgent
    persona_agent = PersonaAgent()
    
    for persona in personas:
        answer = persona_agent.run(persona, "show enterprise sales")
        if persona["role"] == "Store Manager":
            assert "not authorized" in answer.lower() or "store" in answer.lower()
