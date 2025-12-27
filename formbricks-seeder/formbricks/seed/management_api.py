import os
import requests
from dotenv import load_dotenv

load_dotenv()

BASE = os.getenv("FORMBRICKS_BASE_URL")
HEADERS = {
    "Authorization": f"Bearer {os.getenv('FORMBRICKS_API_KEY')}",
    "Content-Type": "application/json"
}

def create_user(user):
    return requests.post(
        f"{BASE}/api/management/users",
        headers=HEADERS,
        json=user
    ).json()

def create_survey(survey):
    return requests.post(
        f"{BASE}/api/management/surveys",
        headers=HEADERS,
        json=survey
    ).json()
