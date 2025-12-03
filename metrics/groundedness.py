def groundedness_metric(answer, retrieved_context):
    return len(set(answer.split()) & set(retrieved_context.split())) / len(answer.split())
