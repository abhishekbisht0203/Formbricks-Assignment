import os
import json
from openai import OpenAI

DATA_DIR = "formbricks/data"

def generate_data():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set")

    client = OpenAI(api_key=api_key)

    prompt = """
    Generate:
    - 5 surveys with realistic questions
    - 10 users with realistic names and roles
    - At least 1 response per survey
    Return JSON with keys: surveys, users, responses
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    data = json.loads(response.choices[0].message.content)

    os.makedirs(DATA_DIR, exist_ok=True)

    with open(f"{DATA_DIR}/surveys.json", "w") as f:
        json.dump(data["surveys"], f, indent=2)

    with open(f"{DATA_DIR}/users.json", "w") as f:
        json.dump(data["users"], f, indent=2)

    with open(f"{DATA_DIR}/responses.json", "w") as f:
        json.dump(data["responses"], f, indent=2)

    print("✅ Data generated successfully")
