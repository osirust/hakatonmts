# GPTHub Research Mirror

`osirust/hakatonmts` now serves as a research/showcase mirror for the `GPTHub` track: it keeps the MVP scaffold, the team plan, the architecture package, and the demo script in one place that is easy to review on GitHub.

## Navigation

- [Official GPTHub plan for April 10, 2026](docs/gpthub-official-plan-2026-04-10.md)
- [Architecture package and Mermaid diagrams](docs/architecture.md)
- [Demo scenarios and 4:30 video script](docs/demo-scenarios.md)

## What To Study Before April 10

- `Open WebUI`: core features, Functions, RAG, web search, HTTPS/Nginx
- `MWS GPT`: product page, quick start, available models, error codes, local PDF docs
- `Memory/RAG`: `PostgreSQL + pgvector`, retrieval, citations, chunking
- `Hosting`: `Linux VM + Docker Compose + HTTPS`, `Vast.ai` only as fallback
- `Deliverables`: architecture PDF, feature template `.xlsx`, demo video `.mp4`, presentation `.pdf`

## Mandatory Feature Status

| Feature | Current state in this mirror |
| --- | --- |
| Text chat | MVP scaffold exists, final runtime fixed on `MWS GPT` |
| Voice chat | Planned as `voice input + ASR + text response` |
| Image generation | Planned via `MWS GPT /images/generations` |
| Audio files + ASR | Planned, requires final multipart verification |
| Image understanding (VLM) | Planned, requires final image payload verification |
| Files + Q&A | MVP scaffold exists, target stack fixed |
| Web search | Planned via `SearXNG` |
| URL parsing | Planned via backend + `trafilatura` |
| Long-term memory | MVP scaffold exists, target stack fixed on `PostgreSQL + pgvector` |
| Auto model selection | MVP scaffold exists, target `GPTHub Auto Pipe` fixed |
| Manual model selection | Planned through native `Open WebUI` model picker |
| Markdown and code | Native `Open WebUI` renderer |

## Quick Start

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
copy .env.example .env
uvicorn app.main:app --reload
```

Open:

- `http://127.0.0.1:8000/docs`

Optional local checks:

```bash
python scripts/bootstrap_demo.py
pytest -q
```

## Repository Notes

- Canonical submission repository: `True Tech Arena / GitLab`
- This GitHub repository is a mirror for research, architecture, demo planning, and MVP context
- Binary deliverables are intentionally not stored here at this stage: architecture is specified in `Mermaid`, and presentation/video are documented as plans first
