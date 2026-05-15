import json
import chromadb
from llama_index.core import VectorStoreIndex, Document
from llama_index.vector_stores.chroma import ChromaVectorStore
from llama_index.core import StorageContext

from app.ai.settings import *

# load products
with open("app/data/products.json", "r") as f:
    products = json.load(f)

documents = []

for product in products:
    text = f"""
    Product Name: {product["name"]}
    Category: {product["category"]}
    Price: {product["price"]}
    Description: {product["description"]}
    """

    documents.append(Document(
        text=text,
        metadata=product
    ))

# Setup ChromaDB
chroma_client = chromadb.PersistentClient(path="./chroma_db")
collection = chroma_client.get_or_create_collection("products")

vector_store = ChromaVectorStore(
    chroma_collection=collection
)

storage_context = StorageContext.from_defaults(vector_store=vector_store)

# Create index
index = VectorStoreIndex.from_documents(
    documents=documents,
    storage_context=storage_context
)

print("Products indexed successfully!")