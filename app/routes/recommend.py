import chromadb

from fastapi import APIRouter
from pydantic import BaseModel

from llama_index.core import VectorStoreIndex
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core import StorageContext

from app.ai.settings import *

router = APIRouter()

class RecommendRequest(BaseModel):
    query: str

# Load vector DB
chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)

collection = chroma_client.get_or_create_collection(
    "products"
)

vector_store = ChromaVectorStore(
    chroma_collection=collection
)

storage_context = StorageContext.from_defaults(
    vector_store=vector_store
)

index = VectorStoreIndex.from_vector_store(
    vector_store=vector_store
)

query_engine = index.as_query_engine(
    similarity_top_k=5
)

@router.post("/recommend")
async def recommend(req: RecommendRequest):
    user_query = req.query
    extract_prompt = f"""
    Extract product filters from this query.

    Return ONLY JSON.

    Query:
    {user_query}

    Example:
    {{
        "category": "",
        "max_price": null,
        "brand": "",
        "tags": []
    }}
    """
    filters = Settings.llm.complete(extract_prompt, response_mode="json")
    # response = await query_engine.aquery(req.query)
    max_price = filters.get("max_price")
    context = ""

    for node in filters:
        context += node.text + "\n"
    recommend_prompt = f"""
    You are an AI shopping assistant.

    User query:
    {user_query}

    Products:
    {context}

    Recommend the best products and explain why.
    """
    final_response = Settings.llm.complete(recommend_prompt)
    return {"response": str(final_response)}