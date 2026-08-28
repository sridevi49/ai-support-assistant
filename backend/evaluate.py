import json
from app import support

TEST_QUERIES = [
    "How do I reset my password?",
    "The app is crashing on startup",
    "I cannot connect to WiFi",
    "Where do I find installation logs?"
]

logs = []

async def run_tests():
    for q in TEST_QUERIES:
        print(f"Running test for: {q}")

        result = await support(q)

        logs.append({
            "query": q,
            "result": result
        })

    with open("evaluation_logs.json", "w") as f:
        json.dump(logs, f, indent=2)

    print("Saved evaluation_logs.json")

import asyncio
asyncio.run(run_tests())
