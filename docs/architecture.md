# GPTHub: архитектурный пакет

Навигация: [README](../README.md) | [Официальный план](gpthub-official-plan-2026-04-10.md) | [Сценарии демо](demo-scenarios.md)

Этот документ фиксирует архитектуру `GPTHub` для GitHub-зеркала. Схемы хранятся здесь в виде `Mermaid` и позже без изменения логики переносятся в `Figma` для экспортируемой PDF-схемы на сдачу.

## Краткая архитектурная схема

GPTHub — это единый чатовый workspace на базе `Open WebUI`. Пользователь работает в одном окне, а отдельный `FastAPI` backend берёт на себя routing, memory, files, URLs, search и explainability. Все модельные вызовы идут через `MWS GPT`.

### Верхнеуровневая схема

```mermaid
flowchart LR
    U["Пользователь"] -->|"текст / голос / аудио / изображение / файл / ссылка"| OW["Open WebUI"]
    OW -->|"Авто-режим"| AUTO["GPTHub Auto Pipe"]
    OW -->|"Ручной режим"| PICKER["Ручной выбор модели"]

    AUTO --> API["FastAPI router"]
    API --> MEM["PostgreSQL + pgvector"]
    API --> ING["Ingestion файлов и ссылок"]
    API --> SEARCH["SearXNG"]
    API --> MWS["MWS GPT API"]

    PICKER --> MWS

    MWS -->|"LLM / coder / VLM / ASR / image / embeddings"| API
    API --> OW
    OW --> TRACE["Бейдж маршрута + citations + memory trace"]
```

## Пользовательский путь

Продукт должен ощущаться как один чат, а не как набор отдельных экранов. Пользователь вводит любой тип данных в одном месте, а система сама определяет нужный путь обработки.

```mermaid
flowchart LR
    A["Вход пользователя"] --> B{"Тип входа"}
    B -->|"текст"| C["Определение intent"]
    B -->|"голос / аудио"| D["ASR route"]
    B -->|"изображение"| E["VLM route"]
    B -->|"файл"| F["Ingestion файла"]
    B -->|"ссылка"| G["Загрузка URL + extraction"]

    C --> H{"Тип задачи"}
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

    N --> O["Ответ в едином чате"]
```

## Контур сервисов

### Основные сервисы

- `Open WebUI`: чатовый интерфейс, точки входа для файла, изображения и аудио, ручной выбор модели, markdown renderer
- `FastAPI router`: intent detection, tool dispatch, search, URL parsing, memory orchestration
- `PostgreSQL + pgvector`: долгосрочные факты, chunk metadata, retrieval index
- `SearXNG`: web search backend без платной внешней зависимости
- `MWS GPT API`: все модельные возможности

### Целевые публичные интерфейсы

- `POST /router/chat`
- `POST /memory/extract`
- `POST /memory/search`
- `POST /ingest/document`
- `POST /ingest/url`
- `POST /search/web`
- `POST /audio/transcribe`
- `POST /images/generate`
- `GET /healthz`

### Согласованные типы

- `RouteDecision`
- `MemoryFact`
- `RetrievedSource`
- `AttachmentDescriptor`
- `DemoScenarioResult`

## Используемые модели

Routing layer — это ядро продукта. Она выбирает, какая модель или какой инструмент должен отвечать, и затем показывает этот выбор пользователю через объяснимую маршрутизацию.

```mermaid
flowchart LR
    T["Обычный текстовый запрос"] --> GT["General LLM"]
    C["Задача на код"] --> CODE["Coder model"]
    I["Входное изображение"] --> VLM["Vision-language model"]
    A["Голос или аудио"] --> ASR["ASR model"]
    D["Интент 'сгенерируй изображение'"] --> IMG["Image generation model"]
    R["Задача по файлу / ссылке / вебу"] --> RET["Retrieval + response model"]
```

### Подтверждённые группы моделей MWS GPT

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

### Какие spikes ещё нужно закрыть

- точный VLM image payload
- точный audio multipart request
- параметры и latency image generation
- качество function calling для tools

## Внешние зависимости

- `Open WebUI`
- `MWS GPT`
- `PostgreSQL`
- `pgvector`
- `SearXNG`
- `trafilatura`
- `Docker Compose`
- `HTTPS` termination

Опционально, но не на core path:

- `Vast.ai` или GPU VM для fallback local inference
- `Figma` для экспортируемой архитектурной PDF-схемы
- `Canva` для презентации
- `Hugging Face` только для model cards

## Почему выбран именно такой стек

- `Open WebUI` даёт готовый chat UX и native model picker
- `FastAPI` делает routing, tools и retrieval прозрачными и тестируемыми
- `MWS GPT` закрывает требование трека по модельным вызовам
- `PostgreSQL + pgvector` позволяют держать memory и file-retrieval в одном стеке
- `SearXNG` позволяет не зависеть от платного web search API
- `trafilatura` достаточно лёгкая и практичная для MVP URL parsing

## Почему training не нужен

На core path мы явно фиксируем **no fine-tuning** и **no LoRA**.

Причины:

- обязательные модальности уже доступны через `MWS GPT`
- трек оценивает end-to-end продукт, а не training pipeline
- главный риск здесь — routing, retrieval quality и UX stability

Что всё равно тюним:

- prompts
- routing rules
- retrieval thresholds
- chunking strategy
- fallback behavior

## Основной путь деплоя

- `1 Linux VM`
- `8 vCPU`
- `16–32 GB RAM`
- `100 GB SSD`
- `Docker Compose`
- `HTTPS`

Это дефолтный путь, потому что тяжёлый inference остаётся на стороне `MWS GPT`.

## Запасной путь с арендованной GPU

GPU-hosting имеет смысл только если:

- один из обязательных `MWS GPT` endpoint'ов нестабилен
- нужен backup local inference path для демо
- команда сознательно строит резервный VLM / ASR / image-gen контур

Практичные fallback-классы:

- `RTX 4090 / 5090`
- `A40 / L40 / L40S`
- `A100 80GB` только если команда выходит далеко за рамки MVP

## Почему мы избегаем локального обучения в MVP

- это даёт меньше очков, чем стабильное и цельное демо
- это добавляет риск по времени и infra
- это отвлекает команду от memory, routing и UX
- у нас уже есть жизнеспособный модельный стек через `MWS GPT`

## Что войдёт в PDF для сдачи

Финальная PDF-схема, экспортированная из `Figma`, должна визуально повторять этот документ и включать:

- одну верхнеуровневую архитектурную схему
- одну схему пользовательского пути
- одну компактную легенду по model routing
- один deployment contour
- подписи для:
  - text
  - code
  - VLM
  - ASR
  - image generation
  - embeddings
  - memory
  - search
  - URL parsing

## Связь артефактов

Этот GitHub-пакет — текстовый источник правды для всех submission-артефактов.

```mermaid
flowchart LR
    PLAN["Официальный план"] --> APDF["Архитектурная PDF-схема"]
    PLAN --> XLSX["Шаблон фич .xlsx"]
    DEMO["Документ со сценариями демо"] --> MP4["Демо-видео .mp4"]
    PLAN --> DECK["Outline презентации"]
    DECK --> PDF["Презентация .pdf"]
```

## Источники

### Источник истины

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
- Локальный файл: `C:\Users\ggdro\Downloads\API Документация MWS GPT.pdf`
- Локальный файл: `C:\Users\ggdro\Downloads\Расширенная документация MWS GPT.pdf`

### Русскоязычные материалы для быстрого онбординга

- [Open WebUI и BotHub на Habr](https://habr.com/ru/companies/bothub/articles/969952/)
- [10 советов по Open WebUI](https://habr.com/ru/companies/hostkey/articles/843838/)
- [Векторный поиск в PostgreSQL: PGVector, SQLAlchemy и FastAPI](https://habr.com/ru/articles/1006364/)
- [Выбираем векторную БД для RAG](https://habr.com/ru/articles/961088/)
- [Мультитенантная платформа AI-агентов с pgvector](https://habr.com/ru/articles/984638/)
- [Docker Compose + Nginx + SSL паттерн на VPS](https://habr.com/ru/sandbox/219682/)

### Подтверждённые живые факты

- live model listing показал группы text, code, embeddings, vision, ASR и image generation
- image generation endpoint отвечает
- ASR endpoint существует и валидирует media type
- обычный текстовый чат отвечает
- точный VLM image payload всё ещё требует отдельного spike
