import os, uuid, chromadb
from typing import List, Dict, Any
from chromadb.utils import embedding_functions

class CompanyMemory:
    def __init__(self, persist_dir: str = "chroma_db", collection_name: str = "poi_companies") -> None:
        os.makedirs(persist_dir, exist_ok=True)
        self.client = chromadb.PersistentClient(path=persist_dir)
        embed = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
        self.col = self.client.get_or_create_collection(collection_name, embedding_function=embed)

    def upsert_results(self, query: str, city: str | None, results: List[Dict[str, Any]]):
        ids, docs, metas = [], [], []
        for r in results:
            rid = str(uuid.uuid4())
            text = f"{r.get('name','')} | {r.get('raw','')}"
            meta = {"query": query, "city": city or "", "name": r.get("name","")}
            ids.append(rid); docs.append(text); metas.append(meta)
        if ids:
            self.col.upsert(ids=ids, documents=docs, metadatas=metas)
