from google.genai import Client
import os

client = Client()

client = Client(api_key=os.getenv("GEMINI_API_KEY"))
models = client.models.list()

for m in models:
    print(m.name)