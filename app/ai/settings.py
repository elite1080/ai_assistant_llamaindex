import os
from dotenv import load_dotenv

from llama_index.llms.google_genai import GoogleGenAI
from llama_index.embeddings.google_genai import GoogleGenAIEmbedding
from llama_index.core import Settings

load_dotenv()

_api_key = os.getenv("GENAI_API_KEY")
Settings.llm = GoogleGenAI(model="gemini-2.5-flash", api_key=_api_key)
Settings.embed_model = GoogleGenAIEmbedding(
    model_name="gemini-embedding-001",
    api_key=_api_key,
)

 