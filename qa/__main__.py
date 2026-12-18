"""Try it from the command line:

    python -m qa ben "What is the salary band for support agents?"
"""
import sys
from pathlib import Path

from qa.answer import answer
from qa.documents import load_documents, load_users

ROOT = Path(__file__).resolve().parent.parent


def main(argv):
    if len(argv) != 3:
        print('Usage: python -m qa <user id> "<question>"')
        return 2
    user_id, question = argv[1], argv[2]
    users = {u.id: u for u in load_users(ROOT / "users.json")}
    if user_id not in users:
        print(f"Unknown user '{user_id}'. Choose from: {', '.join(users)}")
        return 2
    result = answer(users[user_id], question, load_documents(ROOT / "docs"))
    print(result.text)
    if result.sources:
        print(f"(Source: {', '.join(result.sources)})")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
