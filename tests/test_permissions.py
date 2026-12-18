from pathlib import Path

import pytest

from qa.documents import load_documents, load_users
from qa.permissions import allowed_documents

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture(scope="module")
def documents():
    return load_documents(ROOT / "docs")


@pytest.fixture(scope="module")
def users():
    return {u.id: u for u in load_users(ROOT / "users.json")}


def teams_seen(user, documents):
    return {doc.team for doc in allowed_documents(user, documents)}


def test_loads_all_documents(documents):
    assert len(documents) == 15


def test_finance_analyst_sees_only_finance(users, documents):
    assert teams_seen(users["asha"], documents) == {"finance"}


def test_support_agent_sees_only_support(users, documents):
    assert teams_seen(users["ben"], documents) == {"support"}


def test_hr_partner_sees_only_hr(users, documents):
    assert teams_seen(users["chloe"], documents) == {"hr"}


def test_manager_sees_finance_and_support_but_not_hr(users, documents):
    assert teams_seen(users["dev"], documents) == {"finance", "support"}


def test_support_agent_never_gets_salary_document(users, documents):
    ids = {doc.id for doc in allowed_documents(users["ben"], documents)}
    assert "hr-02-salary-bands" not in ids
