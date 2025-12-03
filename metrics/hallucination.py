def hallucination_detected(answer, expected_docs):
    for fact in expected_docs:
        if fact.lower() in answer.lower():
            return False
    return True
