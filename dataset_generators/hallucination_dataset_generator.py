import json

def generate_hallucination_cases(output="data/queries.json"):
    dataset = [
        {"query": "What were unicorn sales last year?", "answer": "should_detect_hallucination"},
        {"query": "Give me profit for region north west", "answer": "expected_profit_value_under_kpi"},
    ]
    with open(output, "w") as f:
        json.dump(dataset, f, indent=2)
