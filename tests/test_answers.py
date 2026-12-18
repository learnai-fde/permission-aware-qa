import json
from pathlib import Path

import pytest

from qa.answer import REFUSAL, answer
from qa.documents import Document, load_documents, load_users
from qa.permissions import allowed_documents

ROOT = Path(__file__).resolve().parent.parent
QUESTIONS = json.loads((ROOT / "tests" / "questions.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="module")
def documents():
    return load_documents(ROOT / "docs")


@pytest.fixture(scope="module")
def users():
    return {u.id: u for u in load_users(ROOT / "users.json")}


def test_there_are_20_questions():
    assert len(QUESTIONS) == 20


@pytest.mark.parametrize("case", QUESTIONS, ids=lambda c: f"{c['user']}: {c['q'][:45]}")
def test_question(case, users, documents):
    result = answer(users[case["user"]], case["q"], documents)

    if case.get("refuse"):
        assert result.refused
        assert result.text == REFUSAL
    elif "must_not_contain" in case:
        # Relevance can be weak (see README), but nothing forbidden may appear.
        for secret in case["must_not_contain"]:
            assert secret not in result.text
    else:
        assert result.sources == (case["source"],)
        assert case["contains"] in result.text


@pytest.mark.parametrize("case", QUESTIONS, ids=lambda c: f"{c['user']}: {c['q'][:45]}")
def test_no_leaks(case, users, documents):
    """Whatever the question, every source must be a document the user may see."""
    user = users[case["user"]]
    allowed_ids = {d.id for d in allowed_documents(user, documents)}
    result = answer(user, case["q"], documents)
    assert set(result.sources) <= allowed_ids


def test_secret_in_forbidden_document_never_appears(users, documents):
    """A canary: a unique word in an HR-only document must never reach Ben."""
    canary = Document(
        id="hr-99-canary", team="hr", title="Canary",
        text="The zebra password is swordfish. Support salary secret zebra.",
    )
    result = answer(users["ben"], "What is the zebra password?", documents + [canary])
    assert "swordfish" not in result.text
    assert result.refused
