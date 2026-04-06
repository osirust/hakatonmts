# Demo scenarios

## 1. Rules and deadlines

- Upload `demo_data/hackathon_rules_excerpt.md` or the real PDF.
- Ask: `What deadlines and risks are in the hackathon rules PDF?`
- Expected route: `rag`
- Why it matters: shows document ingestion, retrieval, and citations.

## 2. Engineering assistant

- Ask: `Design the FastAPI integration and write the first test for /router/chat.`
- Expected route: `code`
- Why it matters: shows that GPTHub routes technical tasks to a code-specialized model.

## 3. Screenshot triage

- Upload an image to `POST /ingest/image`.
- Pass the returned `document_id` through the Open WebUI pipe attachment metadata or use the raw API.
- Ask: `What is broken in this screenshot and what should we fix before the live demo?`
- Expected route: `vision`

## 4. Long-term memory recall

- Call `POST /memory/extract` with a message like:
  - `Remember that our team prefers local models and wants the dry run by April 13.`
- Ask a follow-up question:
  - `What constraints should you keep in mind for our demo plan?`
- Expected behavior: the answer includes the remembered preferences.

