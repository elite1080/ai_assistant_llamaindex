# AI Product Assistant — FastAPI Backend

**Suggested repository names**

| Layout | Name |
|--------|------|
| This folder as its own repo | `ai-product-assistant-backend` |
| Parent app (frontend + backend) | `ai-product-assistant` |
| Short / generic | `product-assistant-api` |

Use **`ai-product-assistant-backend`** if you publish only this service; use **`ai-product-assistant`** if the Git repo contains the full product (e.g. `backend/` + UI).

---

FastAPI service for an AI shopping assistant: **chat** with Google Gemini and **product recommendations** backed by ChromaDB + LlamaIndex.

## Requirements

- Python 3.11+ (3.13 works)
- A [Google AI Studio](https://aistudio.google.com/apikey) API key (`GENAI_API_KEY`)

## Setup

From this directory (`backend/`):

```bash
python -m venv venv
```

**Windows**

```powershell
.\venv\Scripts\activate
pip install -r requirements.txt
```

**macOS / Linux**

```bash
source venv/bin/activate
pip install -r requirements.txt
```

Create a `.env` file:

```env
GENAI_API_KEY=your_key_here
```

Optional: `OPENAI_API_KEY` if you add OpenAI-based features later.

## Run the API

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

- App: [http://127.0.0.1:8000](http://127.0.0.1:8000)
- Interactive docs: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

Always run from the **`backend`** directory so imports resolve and paths like `./chroma_db` are correct.

## Index product data (Chroma)

After changing `app/data/products.json`, rebuild the vector store:

```bash
python -m app.ai.index_products
```

This writes to `./chroma_db` and the `products` collection used by the recommend flow.

## HTTP API

| Method | Path | Body (JSON) | Description |
|--------|------|-------------|-------------|
| `GET` | `/` | — | Health / status message |
| `POST` | `/chat` | `{ "message": "..." }` | Gemini chat completion |
| `POST` | `/recommend` | `{ "query": "..." }` | Recommendation flow (LlamaIndex + Gemini) |

Example:

```bash
curl -X POST http://127.0.0.1:8000/chat ^
  -H "Content-Type: application/json" ^
  -d "{\"message\": \"Hello\"}"
```

## Project layout

```
backend/
├── app/
│   ├── main.py           # FastAPI app & routers
│   ├── ai/
│   │   ├── settings.py   # LlamaIndex Settings (LLM + embeddings)
│   │   └── index_products.py
│   ├── routes/
│   │   ├── chat.py
│   │   └── recommend.py
│   └── data/
│       └── products.json
├── chroma_db/            # Persistent Chroma (generated)
├── requirements.txt
└── .env                  # Not committed; local secrets
```

## Stack

- **FastAPI** — HTTP API
- **Google GenAI (`google-genai`)** — Chat and LLM calls
- **LlamaIndex** — RAG / vector index over products
- **ChromaDB** — Vector store on disk
