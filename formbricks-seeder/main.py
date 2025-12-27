from dotenv import load_dotenv
load_dotenv()   

import sys
from formbricks.cli import handle_formbricks

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python main.py formbricks [up|down|generate|seed]")
        sys.exit(1)

    _, command, action = sys.argv

    if command == "formbricks":
        handle_formbricks(action)
