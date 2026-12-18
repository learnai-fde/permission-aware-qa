"""Decide which documents a user is allowed to see."""


def allowed_documents(user, documents):
    """Return only the documents whose team the user belongs to."""
    return [doc for doc in documents if doc.team in user.teams]
