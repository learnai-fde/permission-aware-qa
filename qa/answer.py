"""Answer a question for one user, using only documents they may see."""
from dataclasses import dataclass

from qa.permissions import allowed_documents
from qa.search import search

REFUSAL = "I can't find that in the documents you have access to."


@dataclass(frozen=True)
class Answer:
    text: str
    sources: tuple  # ids of the documents the answer came from

    @property
    def refused(self):
        return not self.sources


def answer(user, question, documents):
    """Step 1: filter by permission. Step 2: search what is left. Step 3: refuse if nothing fits."""
    visible = allowed_documents(user, documents)
    hits = search(question, visible)
    if not hits:
        return Answer(REFUSAL, ())
    best = hits[0].document
    return Answer(best.text, (best.id,))
