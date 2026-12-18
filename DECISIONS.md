# Decisions

Short notes on choices I made while building this, and why.

## 1. Filter by permission before anything else

**Situation:** The assistant must never reveal a document the user isn't allowed to see.
**Decision:** Filter the documents by the user's teams first, then search only what's left.
**Why:** A model can't leak a document it never sees. Asking it to keep quiet means trusting it to behave.

## 2. Search is word-based, so permission and relevance are separate problems

**Situation:** Ben asks about Acme's payment terms and gets the Acme support ticket, because both mention "Acme Retail" and "contract".
**Decision:** Keep the simple search, record the weak answer as a known limitation, and don't tune the threshold to hide it.
**Why:** Permissions decide who may see what. They don't decide whether an answer is relevant. Fixing relevance is the next step, and it shouldn't change the permission filter.

## 3. No language model yet

**Situation:** Answers are the best matching document, quoted.
**Decision:** Build and test the permission filter and search first, and add a model later behind the same filter.
**Why:** The project runs with no API key, the tests are fast and repeatable, and the security part is proven before the model is added.