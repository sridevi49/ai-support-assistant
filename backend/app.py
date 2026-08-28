from fastapi import FastAPI
from dotenv import load_dotenv
import os
import json
import traceback

from google.genai import Client
from google.genai.types import GenerateContentConfig

from rag import retrieve   # <-- NEW

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
client = Client(api_key=API_KEY)
MODEL_NAME = "models/gemini-3.5-flash"

app = FastAPI()

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/support")
async def support(query: str):

    # 1. Retrieve relevant docs
    retrieved = retrieve(query)

    # 2. Fallback if no docs found
    if len(retrieved) == 0 or retrieved[0][0] < 0.15:
        return {
            "issue_summary": "No relevant documentation found.",
            "steps_to_fix": [
                "Please escalate this issue to human support."
            ],
            "confidence": "low"
        }

    # 3. Build context
    context = "\n\n".join([doc["text"] for _, doc in retrieved])

    # 4. Build prompt
    prompt = f"""
    You are an AI-powered customer support assistant.

    Relevant documentation:
    {context}

    User says: "{query}"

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
