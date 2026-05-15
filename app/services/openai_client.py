import os
from dotenv import load_dotenv
from openai import OpenAI
import google.generativeai as genai
load_dotenv()

print(os.getenv("OPENAI_API_KEY"))

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)
