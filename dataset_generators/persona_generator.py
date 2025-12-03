import json
import random

PERSONAS = [
    {"role": "Store Manager", "kpi_scope": "store-level", "access": ["sales", "inventory"]},
    {"role": "Regional Manager", "kpi_scope": "regional", "access": ["margin", "sales", "inventory"]},
    {"role": "CRO", "kpi_scope": "enterprise", "access": ["all"]}
]

def generate_persona_dataset(output_path="data/personas.json"):
    with open(output_path, "w") as f:
        json.dump(PERSONAS, f, indent=2)
