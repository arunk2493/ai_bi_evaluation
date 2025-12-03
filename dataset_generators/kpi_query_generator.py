import json

def generate_kpi_queries(output="data/expected_answers.json"):
    kpis = {
        "sales last quarter": 1200000,
        "inventory level region east": 87000
    }
    with open(output, "w") as f:
        json.dump(kpis, f, indent=2)
