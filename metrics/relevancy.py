from utils.retrieval_index import retrieval_client

def relevancy_score(query, answer):
    retrieved = retrieval_client.query(query)
    overlap = len(set(retrieved.split()) & set(answer.split()))
    return overlap / max(1, len(answer.split()))
