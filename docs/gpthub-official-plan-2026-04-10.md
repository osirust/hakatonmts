# GPTHub: Official Team Plan for April 10, 2026

Navigation: [README](../README.md) | [Architecture package](architecture.md) | [Demo scenarios](demo-scenarios.md)

This document is the main technical and organizational source of truth for the `GPTHub` track. It translates the official task, the feature template, the MWS GPT materials, and the live API checks into one actionable plan for a 5-person team.

## Официальные требования GPTHub

### Что требует трек

- One AI workspace in a single chat interface
- Text, voice, audio, image, file, and web scenarios in one product flow
- Automatic model/tool selection with a manual override
- Long-term memory that improves the conversation over time
- `Open WebUI` or its fork as the UI base
- `Python` and/or `JavaScript/TypeScript` for the implementation
- Model requests routed through `MWS GPT`

### Что нужно сдать

- Source code repository with a clear launch guide
- Preferably `Docker` or `docker-compose`
- One-line startup for the whole solution
- Architecture scheme with user flow, models, and external dependencies
- Completed `GPTHub` feature template `.xlsx`
- Demo video `.mp4`
- Project presentation `.pdf`

### Что оценивают

- `0-50`: completeness of functionality
- `0-25`: automation quality and memory
- `0-25`: UX/UI and a coherent product flow

Practical reading of the rubric:

- a pile of disconnected screens loses points
- memory must be useful, not decorative
- routing must be explainable and stable
- multimodality has to look like one product, not like separate demos

## Что мы делаем

### Зафиксированные решения

- UI: `Open WebUI`
- model runtime: `MWS GPT`
- orchestration backend: `FastAPI`
- memory and retrieval: `PostgreSQL + pgvector`
- web search: `SearXNG`
- URL ingestion: `trafilatura`
- deployment target: `1 Linux VM + Docker Compose + HTTPS`
- extra feature `13`: `Deep Research`
- extra feature `15`: explainable routing badge
- extra feature `14`: presentation generation only after all mandatory features are green

## Почему GPTHub без обучения

This track is an orchestration and product-integration challenge, not a model-training challenge.

We do **not** plan:

- full fine-tuning
- LoRA
- our own inference cluster for the core path

We do plan:

- model selection
- routing rules
- prompt tuning
- retrieval tuning
- latency and fallback checks

Reason:

- live checks already confirmed `text`, `code`, `embeddings`, `vision`, `ASR`, and `image generation` availability through `MWS GPT`
- the scoring rubric rewards working scenarios, memory, and UX much more than model training

## Что делает Open WebUI, а что делает наш backend

### Open WebUI

- main chat interface
- manual model picker
- file, image, and voice entry points
- markdown and code rendering
- `GPTHub Auto` as a Pipe/Function-like model entry

### Our backend

- routing and intent detection
- file ingestion and chunking
- URL fetch and extraction
- search adapter
- memory extraction and retrieval
- citations, routing logs, and explainability

### MWS GPT

- general LLM
- coding model
- VLM
- embeddings
- ASR
- image generation

## Что именно даёт MWS GPT

## Какие модальности реально доступны через MWS GPT

`GET /v1/models` exposed model groups including:

- text/general:
  - `qwen2.5-72b-instruct`
  - `llama-3.3-70b-instruct`
  - `kimi-k2-instruct`
  - `glm-4.6-357b`
- code:
  - `qwen3-coder-480b-a35b`
  - `gpt-oss-120b`
- vision:
  - `qwen2.5-vl`
  - `qwen2.5-vl-72b`
  - `qwen3-vl-30b-a3b-instruct`
  - `cotype-pro-vl-32b`
- embeddings:
  - `qwen3-embedding-8b`
  - `bge-m3`
- ASR:
  - `whisper-medium`
  - `whisper-turbo-local`
- image generation:
  - `qwen-image`
  - `qwen-image-lightning`

### Что ещё требует spike

- exact image payload shape for VLM input
- exact multipart format for `/v1/audio/transcriptions`
- stable parameters and latency for `/v1/images/generations`
- final function-calling compatibility for search and URL tools

## Какие инструменты внешние, а какие модельные

### Model-based

- text responses
- code generation
- image understanding
- audio transcription
- image generation
- embeddings

### External tools

- web search via `SearXNG`
- URL extraction via backend + `trafilatura`
- memory store and retrieval via `PostgreSQL + pgvector`
- file parsing and chunk storage

This separation matters because the task says requests to models must go through `MWS GPT`, but it does not require search, parsing, or storage to be model-native.

## Какой хостинг нужен

### Primary deployment path

- `1 Linux VM`
- `8 vCPU`
- `16-32 GB RAM`
- `100 GB SSD`
- `Docker Compose`
- `HTTPS`

Why this is enough:

- inference goes through `MWS GPT`
- `Open WebUI`, `FastAPI`, `PostgreSQL`, and `SearXNG` do not require GPU
- microphone access and a stable demo need HTTPS more than they need local inference

## Когда нужен Vast.ai, а когда не нужен

Use `Vast.ai` or a GPU VM only if:

- a mandatory multimodal endpoint in `MWS GPT` turns out unstable
- a local fallback is needed for `VLM`, `ASR`, or image generation
- we deliberately want a backup demo contour with local models

### When Vast.ai is not needed

- when all mandatory model calls are served by `MWS GPT`
- when the main risk is UX and orchestration, not inference capacity

## Что надо проверить в день старта

- `GET /v1/models` and a categorized live model list
- text chat success on the chosen general model
- exact VLM request payload
- exact ASR multipart request
- image generation endpoint behavior
- function-calling support or tool-calling fallback
- `Open WebUI` model picker + custom auto route concept
- `GitLab True Tech Arena` push/pull access

## Что входит в MVP

### Mandatory path

| # | Feature | Planned implementation |
| --- | --- | --- |
| 1 | Text chat | `Open WebUI` + `MWS GPT /chat/completions` |
| 2 | Voice chat | voice input -> `MWS GPT ASR` -> text answer |
| 3 | Image generation | backend action -> `MWS GPT /images/generations` |
| 4 | Audio files + ASR | file upload -> normalize -> `Whisper` via `MWS GPT` |
| 5 | Images (VLM) | image upload -> VLM route through `MWS GPT` |
| 6 | Files + answers | parse -> chunk -> embed -> retrieve -> answer with citations |
| 7 | Internet search | `SearXNG` + backend search tool |
| 8 | URL parsing | auto-detect URL -> fetch -> extract -> answer |
| 9 | Long-term memory | facts/preferences/project notes in `PostgreSQL + pgvector` |
| 10 | Auto model selection | `GPTHub Auto` router with clear rules and fallback |
| 11 | Manual model selection | native `Open WebUI` model picker |
| 12 | Markdown and code | native `Open WebUI` renderer |

## Что можно оставить на бонус

- `13. Deep Research`:
  - multi-search
  - multi-URL synthesis
  - citation-based answer
- `15. Explainable routing`:
  - badge or trace showing why a route was selected
- `14. Presentation generation`:
  - only after the whole mandatory path is stable

## Что исследовать сегодня на созвоне

### Source of truth first

- `Open WebUI` features, functions, RAG, search, and HTTPS docs
- `MWS GPT` product page, docs, quick start, available models, and local PDFs
- the official `GPTHub` feature template

### Team onboarding second

- Russian explainers on `Open WebUI`
- Russian explainers on `pgvector`
- Russian explainers on `Whisper`
- Russian explainers on `Docker Compose + HTTPS`

### Specific questions to close

- which exact general model is default for latency vs quality
- whether function calling is reliable enough or if tool dispatch stays in the backend
- what format of memory facts is both simple and useful
- what to show in the 4:30 demo without overloading it

## План старта 10 апреля по времени

- `12:00-12:30` Compare the final official task text with this plan and fix only mandatory mismatches
- `12:30-13:30` Run live `MWS GPT` probes and document what works
- `13:30-14:15` Freeze architecture and user flow
- `14:15-15:00` Assign ownership across 5 people and fix GitLab auth
- `15:00-18:00` Raise the skeleton in the working repo:
  - `Open WebUI`
  - backend
  - `PostgreSQL`
  - `SearXNG`
  - healthcheck
- `18:00-end of day` Build the first end-to-end scenario:
  - text chat
  - auto route
  - manual route
  - file upload
  - memory save/retrieve

## Роли на 5 человек

- `Person 1 - PM / architect`:
  - scope freeze
  - feature template ownership
  - architecture scheme
  - pitch narrative
- `Person 2 - Open WebUI / frontend`:
  - model picker
  - auto/manual UX
  - upload UX
  - routing badge
  - citations and memory UI
- `Person 3 - backend / data`:
  - `FastAPI`
  - file and URL ingestion
  - search integration
  - `PostgreSQL + pgvector`
- `Person 4 - AI / LLM`:
  - `MWS GPT` client
  - routing rules
  - prompts
  - ASR / VLM / image generation
  - eval prompts
- `Person 5 - DevOps / QA / demo`:
  - `Docker Compose`
  - `HTTPS`
  - domain and envs
  - smoke tests
  - demo recording
  - final packaging

## Какие риски снимаем в первый день

- `GitLab access blocker`: set SSH key or PAT/password for HTTPS immediately
- `MWS multimodal ambiguity`: run real payload tests before building UX around them
- `over-scoping`: lock mandatory features before touching bonus work
- `demo instability`: build the first end-to-end story before polishing
- `false training path`: explicitly ban fine-tuning and LoRA from the MVP critical path

## Как будем заполнять GPTHub шаблон фич

### Rules

- mark only what can be shown in the demo
- in `Как и через что работает`, write:
  - endpoint or service
  - model
  - where it appears in the UI

### Example style for the entries

- `Text chat`: `Open WebUI + MWS GPT /v1/chat/completions, default general model, one shared chat window`
- `Files and answers`: `upload -> backend parser -> chunking -> embeddings via MWS GPT -> retrieval -> answer with citations`
- `Auto model selection`: `GPTHub Auto backend router selects general/code/vision/asr/image route and returns explainable trace`

By the evening of `April 10, 2026`, the team should already have draft text for rows `1-12`.

## Скелет презентации на 10–12 слайдов

1. Problem: fragmented AI workflows
2. Why current tools fail in daily work
3. GPTHub solution and JTBD
4. End-to-end user flow
5. Architecture
6. Model map in `MWS GPT`
7. Mandatory features
8. Memory and routing quality
9. Demo scenarios
10. Deployment and launch
11. Business value / why this matters
12. Roadmap and next steps

## Как используем GitHub, Figma, Canva и Hugging Face

- `GitHub`: research/showcase mirror, readable Markdown, Mermaid, and linked sources
- `GitLab True Tech Arena`: canonical submission repository
- `Figma`: transfer the architecture diagrams from Mermaid into the final exportable PDF without inventing a different architecture
- `Canva`: build the presentation only after the slide outline is fixed in this document
- `Hugging Face`: use model cards and secondary model context only, never as the runtime recommendation for this track

## Согласованные интерфейсы

These are the target public interfaces for the canonical implementation repo:

- `POST /router/chat`
- `POST /memory/extract`
- `POST /memory/search`
- `POST /ingest/document`
- `POST /ingest/url`
- `POST /search/web`
- `POST /audio/transcribe`
- `POST /images/generate`
- `GET /healthz`

Agreed types:

- `RouteDecision`
- `MemoryFact`
- `RetrievedSource`
- `AttachmentDescriptor`
- `DemoScenarioResult`

## Источники

### Source of truth

- [Open WebUI repo](https://github.com/open-webui/open-webui)
- [Open WebUI Features](https://docs.openwebui.com/features/)
- [Open WebUI Functions](https://docs.openwebui.com/features/extensibility/plugin/functions/)
- [Open WebUI RAG](https://docs.openwebui.com/features/chat-conversations/rag/)
- [Open WebUI Agentic Search](https://docs.openwebui.com/features/chat-conversations/web-search/agentic-search/)
- [Open WebUI HTTPS/Nginx](https://docs.openwebui.com/reference/https/nginx/)
- [MWS GPT product page](https://mws.ru/services/mws-gpt/)
- [MWS GPT docs](https://mws.ru/docs/cloud-platform/gpt/)
- [MWS GPT quick start](https://mws.ru/docs/cloud-platform/gpt/general/quickstart-gpt.html)
- [MWS GPT available models](https://mws.ru/docs/cloud-platform/gpt/general/gpt-models.html)
- [MWS GPT error codes](https://mws.ru/docs/cloud-platform/gpt/general/error-codes.html)
- Local file: `C:\Users\ggdro\Downloads\API Документация MWS GPT.pdf`
- Local file: `C:\Users\ggdro\Downloads\Расширенная документация MWS GPT.pdf`
- Local file: `C:\Users\ggdro\Downloads\GPTHub шаблон фич (1).xlsx`

### Russian onboarding materials

- [Open WebUI и BotHub на Habr](https://habr.com/ru/companies/bothub/articles/969952/)
- [10 советов по Open WebUI](https://habr.com/ru/companies/hostkey/articles/843838/)
- [Векторный поиск в PostgreSQL: PGVector, SQLAlchemy и FastAPI](https://habr.com/ru/articles/1006364/)
- [Выбираем векторную БД для RAG](https://habr.com/ru/articles/961088/)
- [Мультитенантная платформа AI-агентов с pgvector](https://habr.com/ru/articles/984638/)
- [Whisper на Habr](https://habr.com/ru/company/ods/blog/692246/)
- [Whisper vs Vosk](https://habr.com/ru/articles/814057/)
- [Бенчмарк ASR на русском](https://habr.com/ru/articles/938438/)
- [Docker Compose + Nginx + SSL паттерн на VPS](https://habr.com/ru/sandbox/219682/)
- [MWS GPT model hub news](https://mws.ru/news/mws-cloud-otkryvaet-dostup-k-odnoj-iz-krupnejshih-opensorsnyh-llm-v-mire/)
- [MWS GPT function-calling and large-model news](https://mws.ru/news/mts-web-services-otkryvaet-dostup-k-sverhbolshim-kitajskim-yazykovym-modelyam-v-servise-mws-gpt/)

### Live-confirmed facts

- `GET /v1/models` exposed text, code, embeddings, vision, ASR, and image-generation families
- image generation endpoint responded successfully
- ASR endpoint exists and validates media type
- text-only chat responded successfully
- exact VLM image payload still needs a dedicated spike
