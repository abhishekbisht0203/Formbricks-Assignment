from formbricks.docker import up, down
from formbricks.generate.generator import generate_data
from formbricks.seed.seeder import seed_data


def handle_formbricks(action: str):
    if action == "up":
        up()
    elif action == "down":
        down()
    elif action == "generate":
        generate_data()
    elif action == "seed":
        seed_data()
    else:
        raise ValueError(f"Unknown action: {action}")
