import allure

def test_conversation_basic(agents, queries):
    conv, *_ = agents
    for case in queries:
        with allure.step(f"Query: {case['query']}"):
            response = conv.run(case["query"])
            assert response is not None
