"""Keyword search over a list of documents.

Deliberately simple: no model, no embeddings. Words are cut to their first
5 letters so "refund", "refunds" and "refunded" match each other.
"""
import re
from dataclasses import dataclass

STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "do", "does", "for",
    "from", "get", "how", "i", "if", "in", "is", "it", "me", "much", "my", "of",
    "on", "or", "our", "should", "that", "the", "their", "there", "to", "was",
    "we", "what", "when", "where", "which", "while", "who", "with", "you",
}

MIN_COVERAGE = 0.6  # share of the question's words that must appear in a document
MIN_MATCHED = 2     # and at least this many words


@dataclass(frozen=True)
class Hit:
    document: object
    coverage: float
    matched: int


def stems(text):
    """Lowercase words, minus stopwords, each cut to 5 letters."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {w[:5] for w in words if w not in STOPWORDS}


def search(question, documents):
    """Return documents that match the question, best first.

    Only searches the documents it is given. Permission filtering happens
    before this function is called, so it can never see a forbidden document.
    """
    wanted = stems(question)
    if not wanted:
        return []
    hits = []
    for doc in documents:
        found = wanted & stems(doc.title + " " + doc.text)
        coverage = len(found) / len(wanted)
        if len(found) >= MIN_MATCHED and coverage >= MIN_COVERAGE:
            hits.append(Hit(doc, coverage, len(found)))
    hits.sort(key=lambda h: (h.coverage, h.matched), reverse=True)
    return hits
