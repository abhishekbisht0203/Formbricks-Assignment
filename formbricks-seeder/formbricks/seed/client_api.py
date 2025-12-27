import requests
import os

BASE = os.getenv("FORMBRICKS_BASE_URL")

def submit_response(survey_id, response):
    return requests.post(
        f"{BASE}/api/client/surveys/{survey_id}/responses",
        json=response
    ).json()
