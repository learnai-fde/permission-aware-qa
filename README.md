# Permission-aware document Q&A

A small Python service that answers questions using only the documents the asking user is allowed to see, and cites its sources.

## The problem

A company has documents that different people can access. Finance sees contracts, support sees tickets, managers see both. If an AI assistant answers from all of them, it must never reveal a document the user isn’t allowed to see.

## What I’m building

- Retrieval that filters by permission before the model sees anything
- Answers that cite the documents they came from
- A refusal when the user has no allowed document that answers the question

## Scope

**In:**
- About 15 sample documents across 3 teams
- 4 test users with different access
- Permission filtering at retrieval time
- Answers with citations

**Out:**
- A user interface
- A real login system
- Real company data
- Cloud deployment

## How I’ll know it works

- 20 test questions, each with an expected answer or an expected refusal
- Zero permission leaks across all tests
- Tests run automatically on every push

## Risks I expect

- Permissions checked too late in the pipeline
- Documents split into chunks that lose their access label
- A model that answers from memory when nothing is found

## How it works

```
question + user
      |
      v
1. filter documents by the user's teams   <- permission check, before anything else
      |
      v
2. keyword search over the remaining documents
      |
      v
3. return the best document with its source, or a refusal
```

The model never sees a document the user can't access, so there is nothing to leak.

## Try it

```
pip install -r requirements-dev.txt
python -m qa ben "What is the salary band for support agents?"
python -m qa chloe "What are the salary bands for senior agents?"
python -m pytest
```

Users: `asha` (finance), `ben` (support), `chloe` (HR), `dev` (finance and support).

## Results

- 20 test questions across 4 users, plus a canary test that plants a secret in a forbidden document
- Permission leaks: 0
- Tests run on every push (GitHub Actions)

## What it does not do yet

- **Search is basic.** It matches words, not meaning. A question can match a document that mentions the same words but doesn't answer it. For example, Ben asking about Acme's payment terms gets the Acme support ticket, not the finance contract. That is a relevance problem, not a permission leak, and it is the next thing to improve.
- **No language model.** Answers are the best matching document, quoted. Adding a model comes after retrieval is better, and the permission filter stays in front of it.
- **Permissions are team labels only.** Real systems need roles, groups and document-level rules.

## Status

Working end to end: permission filter, search, answers with sources, 20 test questions, CI. Next: better search, then a language model behind the same permission filter.

Part of the free FDE roadmap at https://learnai.dev
