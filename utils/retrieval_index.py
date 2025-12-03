from llama_index.core import SimpleDirectoryReader, VectorStoreIndex
from config.settings import RETRIEVAL_DOCS_PATH

class RetrievalIndex:
    def __init__(self):
        docs = SimpleDirectoryReader(RETRIEVAL_DOCS_PATH).load_data()
        self.index = VectorStoreIndex.from_documents(docs)

    def query(self, text):
        query_engine = self.index.as_query_engine()
        return query_engine.query(text).response

retrieval_client = RetrievalIndex()
