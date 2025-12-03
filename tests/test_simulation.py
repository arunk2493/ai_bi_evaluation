def test_simulation_output(agents):
    *_, sim, _ = agents
    response = sim.run("simulate price drop 5%")
    assert "simulation" in response.lower() or "impact" in response.lower()
