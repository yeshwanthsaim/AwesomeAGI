"""Chroma DB wrapper for storing and retrieving company POIs."""
from typing import List, Dict, Any
import os
import uuid
import chromadb
from chromadb.utils import embedding_functions

class CompanyMemory:
    """Lightweight memory over Chroma for POIs.

    - Each document is a company card (name + address + rating + url)
    - Metadata stores original query and city
    """
    def __init__(self, persist_dir: str = "chroma_db", collection_name: str = "poi_companies") -> None:
        os.makedirs(persist_dir, exist_ok=True)
        self.client = chromadb.PersistentClient(path=persist_dir)
        # SentenceTransformer runs locally; change model if needed.
        embed = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
        self.col = self.client.get_or_create_collection(collection_name, embedding_function=embed)

    def upsert_results(self, query: str, city: str | None, results: List[Dict[str, Any]]):
        ids, docs, metas = [], [], []
        for r in results:
            rid = str(uuid.uuid4())
            text = f"{r.get('name','')} | {r.get('address','')} | {r.get('rating','')} | {r.get('url','')}"
            meta = {"query": query, "city": city or "", "name": r.get("name",""), "address": r.get("address",""), "rating": r.get("rating",""), "url": r.get("url","")}
            ids.append(rid); docs.append(text); metas.append(meta)
        if ids:
            self.col.upsert(ids=ids, documents=docs, metadatas=metas)

    def search_similar(self, text: str, n: int = 5):
        return self.col.query(query_texts=[text], n_results=n)
