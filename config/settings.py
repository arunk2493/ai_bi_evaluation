import json
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))

def load_secret(path="config/secrets.json"):
    try:
        with open(path) as f:
            return json.load(f)
    except:
        raise FileNotFoundError("Create config/secrets.json from secrets_example.json")

SECRETS = load_secret()

GEMINI_API_KEY = SECRETS["GEMINI_API_KEY"]
EMBED_MODEL = "models/embedding-001"
MODEL_NAME = "models/gemini-1.5-pro"

DATA_PATH = os.path.join(BASE_DIR, "data")
RETRIEVAL_DOCS_PATH = os.path.join(DATA_PATH, "retrieval_docs")
