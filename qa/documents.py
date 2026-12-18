"""Load documents and users from disk."""
import json
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Document:
    id: str
    team: str
    title: str
    text: str


@dataclass(frozen=True)
class User:
    id: str
    name: str
    teams: tuple


def load_documents(docs_dir):
    """Read every .md file in docs_dir. Each file starts with a small header."""
    documents = []
    for path in sorted(Path(docs_dir).glob("*.md")):
        header, body = _split_header(path.read_text(encoding="utf-8"))
        documents.append(
            Document(
                id=path.stem,
                team=header["team"],
                title=header["title"],
                text=body.strip(),
            )
        )
    return documents


def load_users(users_file):
    """Read users.json into a list of User objects."""
    raw = json.loads(Path(users_file).read_text(encoding="utf-8"))
    return [User(id=u["id"], name=u["name"], teams=tuple(u["teams"])) for u in raw]


def _split_header(content):
    """Split '--- key: value ---' header from the body."""
    parts = content.split("---", 2)
    if len(parts) != 3:
        raise ValueError("document is missing its --- header ---")
    header = {}
    for line in parts[1].strip().splitlines():
        key, _, value = line.partition(":")
        header[key.strip()] = value.strip()
    return header, parts[2]
