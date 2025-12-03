import allure

def test_kpi_accuracy(agents, expected):
    _, kpi_agent, *_ = agents
    for query, exp in expected.items():
        with allure.step(query):
            result = kpi_agent.run(query)
            assert str(exp) in result
