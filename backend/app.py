from fastapi import FastAPI
from dotenv import load_dotenv
import os
import json
import traceback

from google.genai import Client
from google.genai.types import GenerateContentConfig

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = Client(api_key=API_KEY)

# Use a text-capable model your SDK supports
MODEL_NAME = "models/gemini-3.5-flash"

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/support")
async def support(query: str):

    prompt = f"""
    You are an AI-powered customer support assistant.

    The user says: "{query}"

    Return ONLY valid JSON:

    {{
      "issue_summary": "",
      "steps_to_fix": [],
      "confidence": ""
    }}
    """

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config=GenerateContentConfig(
                temperature=0.2
            )
        )

        text = response.text
        return json.loads(text)

    except Exception as e:
        print("\n===== FULL ERROR TRACEBACK =====")
        traceback.print_exc()
        print("===== END TRACEBACK =====\n")

        return {
            "error": "Gemini API error",
            "details": str(e),
            "traceback": traceback.format_exc()
        }
