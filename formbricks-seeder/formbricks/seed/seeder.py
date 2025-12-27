import json
from .management_api import create_user, create_survey
from .client_api import submit_response

DATA = "formbricks/data"

def seed_data():
    users = json.load(open(f"{DATA}/users.json"))
    surveys = json.load(open(f"{DATA}/surveys.json"))
    responses = json.load(open(f"{DATA}/responses.json"))

    for user in users:
        create_user(user)

    survey_ids = {}
    for s in surveys:
        res = create_survey(s)
        survey_ids[s["title"]] = res["id"]

    for r in responses:
        submit_response(
            survey_ids[r["survey_title"]],
            r["answers"]
        )

    print("✅ Seeding complete")
