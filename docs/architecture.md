# GPTHub Architecture Package

Navigation: [README](../README.md) | [Official plan](gpthub-official-plan-2026-04-10.md) | [Demo scenarios](demo-scenarios.md)

This document is the architecture specification for the `GPTHub` research mirror. It is written for GitHub first, with diagrams stored as `Mermaid`. The same content is intended to be transferred later into `Figma` for the final submission PDF.

## Краткая архитектурная схема

GPTHub is a single chat workspace built on `Open WebUI`. The UI stays familiar and lightweight, while a dedicated `FastAPI` backend handles routing, memory, files, URLs, search, and explainability. All model requests go through `MWS GPT`.

### High-level architecture

```mermaid
flowchart LR
    U["User"] -->|"text / voice / audio / image / file / url"| OW["Open WebUI"]
    OW -->|"Auto mode"| AUTO["GPTHub Auto Pipe"]
    OW -->|"Manual mode"| PICKER["Manual model picker"]

    AUTO --> API["FastAPI router"]
    API --> MEM["PostgreSQL + pgvector"]
    API --> ING["File/URL ingestion"]
    API --> SEARCH["SearXNG"]
    API --> MWS["MWS GPT API"]

    PICKER --> MWS

    MWS -->|"LLM / coder / VLM / ASR / image / embeddings"| API
    API --> OW
    OW --> TRACE["Routing badge + citations + memory trace"]
```

## User Flow

The product must feel like one chat, not a collection of separate tools. The user enters any input type in the same interface, and the system determines the correct processing route.

```mermaid
flowchart LR
    A["User input"] --> B{"Input type"}
    B -->|"text"| C["Intent detection"]
    B -->|"voice / audio"| D["ASR route"]
    B -->|"image"| E["VLM route"]
    B -->|"file"| F["File ingestion"]
    B -->|"url"| G["URL fetch + extraction"]

    C --> H{"Task intent"}
    D --> H
    E --> H
    F --> I["Retrieval context"]
    G --> I

    H -->|"general"| J["General LLM"]
    H -->|"code"| K["Coder model"]
    H -->|"draw"| L["Image generation model"]
    H -->|"search"| M["Search + synthesis"]

    I --> N["Memory augmentation"]
    J --> N
    K --> N
    L --> N
    M --> N

    N --> O["One unified chat response"]
```

## Контур сервисов

### Core services

- `Open WebUI`: chat interface, file/image/audio entry points, manual model picker, markdown renderer
- `FastAPI router`: intent detection, tool dispatch, search, URL parsing, memory orchestration
- `PostgreSQL + pgvector`: long-term facts, chunk metadata, retrieval index
- `SearXNG`: search backend without a paid web search dependency
- `MWS GPT API`: all model-backed capabilities

### Target public interfaces

- `POST /router/chat`
- `POST /memory/extract`
- `POST /memory/search`
- `POST /ingest/document`
- `POST /ingest/url`
- `POST /search/web`
- `POST /audio/transcribe`
- `POST /images/generate`
- `GET /healthz`

### Agreed types

- `RouteDecision`
- `MemoryFact`
- `RetrievedSource`
- `AttachmentDescriptor`
- `DemoScenarioResult`

## Используемые модели

The routing layer is the product core. It decides which model or tool should answer, and later exposes this choice back to the user through explainable routing.

```mermaid
flowchart LR
    T["Plain text task"] --> GT["General LLM"]
    C["Coding task"] --> CODE["Coder model"]
    I["Image input"] --> VLM["Vision-language model"]
    A["Voice or audio"] --> ASR["ASR model"]
    D["'Generate an image' intent"] --> IMG["Image generation model"]
    R["File / URL / web task"] --> RET["Retrieval + response model"]
```

### Live-confirmed MWS GPT modality groups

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

### Open spikes that still matter

- exact VLM image payload format
- exact audio multipart request format
- image generation parameters and latency profile
- function-calling support quality for tool dispatch

## Внешние зависимости

- `Open WebUI`
- `MWS GPT`
- `PostgreSQL`
- `pgvector`
- `SearXNG`
- `trafilatura`
- `Docker Compose`
- `HTTPS` termination layer

Optional, not on the core path:

- `Vast.ai` or a GPU VM for fallback local multimodal inference
- `Figma` for architecture PDF export
- `Canva` for presentation assembly
- `Hugging Face` for model card references only

## Почему выбран именно такой стек

- `Open WebUI` gives a ready-made chat UX and native model picker
- `FastAPI` keeps tool logic, routing, and retrieval explicit and easy to test
- `MWS GPT` satisfies the competition requirement for model calls
- `PostgreSQL + pgvector` keeps memory and file retrieval in one stack
- `SearXNG` avoids introducing a paid external search dependency
- `trafilatura` is enough for clean URL extraction in the MVP

## Почему training не нужен

This architecture assumes **no fine-tuning** and **no LoRA** on the core path.

Reasons:

- the required modalities are already available through `MWS GPT`
- the track scores end-to-end product value, not custom model training
- the biggest risks are routing, retrieval quality, and UX reliability

What we still tune:

- prompts
- routing rules
- retrieval thresholds
- chunking strategy
- fallback behavior

## Primary Deployment Path

- `1 Linux VM`
- `8 vCPU`
- `16-32 GB RAM`
- `100 GB SSD`
- `Docker Compose`
- `HTTPS`

This is the default path because `MWS GPT` handles the expensive inference work.

## Fallback With Rented GPU

Fallback GPU hosting is relevant only if:

- a mandatory `MWS GPT` multimodal endpoint is unstable
- a backup local inference path is required for the demo
- the team deliberately wants a local VLM / ASR / image-generation safety net

Recommended fallback classes:

- `RTX 4090 / 5090`
- `A40 / L40 / L40S`
- `A100 80GB` only if the team intentionally goes beyond MVP

## Why We Avoid Local Training for MVP

- it does not improve the score as much as a stable, coherent demo
- it introduces infra and time risk
- it can easily steal focus from memory, routing, and UX
- the team already has a viable model stack through `MWS GPT`

## What Goes Into the Submission PDF

The final architecture PDF exported from `Figma` must visually match this document and include:

- one high-level architecture diagram
- one user flow diagram
- one short model routing legend
- one deployment contour
- labels for:
  - text
  - code
  - VLM
  - ASR
  - image generation
  - embeddings
  - memory
  - search
  - URL parsing

## Deliverables Flow

This GitHub package is the planning source for all submission artifacts.

```mermaid
flowchart LR
    PLAN["Official plan doc"] --> APDF["Architecture PDF"]
    PLAN --> XLSX["Feature template .xlsx"]
    DEMO["Demo scenarios doc"] --> MP4["Demo video .mp4"]
    PLAN --> DECK["Presentation outline"]
    DECK --> PDF["Presentation .pdf"]
```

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

### Russian onboarding materials

- [Open WebUI и BotHub на Habr](https://habr.com/ru/companies/bothub/articles/969952/)
- [10 советов по Open WebUI](https://habr.com/ru/companies/hostkey/articles/843838/)
- [Векторный поиск в PostgreSQL: PGVector, SQLAlchemy и FastAPI](https://habr.com/ru/articles/1006364/)
- [Выбираем векторную БД для RAG](https://habr.com/ru/articles/961088/)
- [Мультитенантная платформа AI-агентов с pgvector](https://habr.com/ru/articles/984638/)
- [Docker Compose + Nginx + SSL паттерн на VPS](https://habr.com/ru/sandbox/219682/)

### Live-confirmed facts

- live model listing exposed text, code, embeddings, vision, ASR, and image-generation groups
- image generation endpoint responded
- ASR endpoint exists and validates media type
- text-only chat responded
- VLM image payload still needs a dedicated spike
