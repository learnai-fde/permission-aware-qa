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


Part of the free FDE roadmap at https://learnai.dev
