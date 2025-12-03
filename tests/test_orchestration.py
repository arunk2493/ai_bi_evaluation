def test_orchestration(agents):
    *_, orch = agents
    result = orch.run("simulate supply chain delay")
    assert "simulate" in result.lower() or "impact" in result.lower()
