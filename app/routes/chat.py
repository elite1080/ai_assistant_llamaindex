from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from google import genai
import os
from dotenv import load_dotenv

load_dotenv()

router = APIRouter()

client = genai.Client(api_key=os.getenv("GENAI_API_KEY"))

print("GENAI_API_KEY:", os.getenv("GENAI_API_KEY"))

class ChatRequest(BaseModel):
    message: str

@router.post("/chat")
async def chat(req: ChatRequest):
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[req.message]
        )

        return {
            "response": response.text
        }
    except Exception as e:
        return HTTPException(status_code=500, detail=str(e))
