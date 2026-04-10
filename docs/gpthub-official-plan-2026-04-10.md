# GPTHub: официальный план команды на 10 апреля 2026

Навигация: [README](../README.md) | [Архитектурный пакет](architecture.md) | [Сценарии демо](demo-scenarios.md)

Этот документ — главный организационно-технический источник правды для трека `GPTHub`. Он собирает в одном месте официальное условие, шаблон фич, материалы `MWS GPT`, live-проверки API и практический план работы команды из 5 человек.

## Официальные требования GPTHub

### Что требует трек

- единое AI-пространство в одном чате
- текстовые, голосовые, аудио-, image-, file- и web-сценарии в одном пользовательском потоке
- автоматический выбор модели или инструмента с ручным override
- долгосрочная память, которая реально помогает диалогу
- `Open WebUI` или его форк как основа интерфейса
- `Python` и/или `JavaScript/TypeScript` как обязательный стек доработки
- запросы к моделям через `MWS GPT`

### Что нужно сдать

- репозиторий с исходным кодом
- понятную инструкцию по запуску
- желательно `Docker` или `docker-compose`
- однострочный запуск всего решения
- краткую архитектурную схему с user flow, моделями и внешними зависимостями
- заполненный шаблон `GPTHub` по обязательным и дополнительным фичам
- демо-видео `.mp4`
- презентацию `.pdf`

### Что оценивают

- `0–50`: полнота функциональности
- `0–25`: качество автоматизации и памяти
- `0–25`: UX/UI и цельность пользовательского сценария

Практический вывод:

- набор разрозненных экранов теряет баллы
- память должна быть полезной, а не формальной
- маршрутизация должна быть понятной и устойчивой
- мультимодальность должна выглядеть как один продукт, а не как серия несвязанных фокусов

## Что мы делаем

### Зафиксированные решения

- UI: `Open WebUI`
- основной runtime моделей: `MWS GPT`
- orchestration backend: `FastAPI`
- memory и retrieval: `PostgreSQL + pgvector`
- web search: `SearXNG`
- URL ingestion: `trafilatura`
- deployment target: `1 Linux VM + Docker Compose + HTTPS`
- дополнительная фича `13`: `Deep Research`
- дополнительная фича `15`: бейдж объяснимой маршрутизации
- дополнительная фича `14`: генерация презентаций только после зелёных обязательных фич

## Почему GPTHub без обучения

Этот трек — задача на orchestration, routing, memory и product UX, а не на обучение собственных моделей.

Что мы **не** делаем:

- full fine-tuning
- LoRA
- свой inference-кластер для основного пути

Что мы делаем:

- model selection
- routing rules
- prompt tuning
- retrieval tuning
- latency checks
- fallback strategy

Почему это решение фиксируем сразу:

- live-проверки уже показали доступность `text`, `code`, `embeddings`, `vision`, `ASR` и `image generation` через `MWS GPT`
- критерии сильнее награждают работающий продукт, память и UX, чем training pipeline

## Что делает Open WebUI, а что делает наш backend

### Open WebUI

- основной чатовый интерфейс
- ручной выбор модели
- входные точки для file / image / voice
- отображение Markdown и кода
- entry point для `GPTHub Auto`

### Наш backend

- routing и intent detection
- ingest файлов и ссылок
- извлечение и поиск по памяти
- search adapter
- citations
- explainability
- glue-код между UI, retrieval и `MWS GPT`

### Что именно даёт MWS GPT

- general LLM
- coder model
- VLM
- embeddings
- ASR
- image generation

## Какие модальности реально доступны через MWS GPT

По live-проверке `GET /v1/models` на `10 апреля 2026` видны группы моделей:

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

- точный image payload для VLM
- точный multipart-формат для `/v1/audio/transcriptions`
- параметры и latency для `/v1/images/generations`
- качество function calling или его безопасный backend-fallback

## Какие инструменты внешние, а какие модельные

### Модельные

- текстовые ответы
- кодогенерация
- анализ изображений
- распознавание аудио
- генерация изображений
- embeddings

### Внешние инструменты

- web search через `SearXNG`
- URL extraction через backend + `trafilatura`
- память и retrieval через `PostgreSQL + pgvector`
- file parsing и хранение chunk metadata

Это важно, потому что модели обязаны идти через `MWS GPT`, но search, parsing и storage не обязаны быть модельными сервисами.

## Какой хостинг нужен

### Основной путь деплоя

- `1 Linux VM`
- `8 vCPU`
- `16–32 GB RAM`
- `100 GB SSD`
- `Docker Compose`
- `HTTPS`

Почему этого достаточно:

- inference идёт через `MWS GPT`
- `Open WebUI`, `FastAPI`, `PostgreSQL` и `SearXNG` не требуют GPU
- для микрофона и стабильного демо важнее `HTTPS`, чем локальная видеокарта

## Когда нужен Vast.ai, а когда не нужен

Используем `Vast.ai` или GPU VM только если:

- один из обязательных мультимодальных endpoint'ов `MWS GPT` оказывается нестабилен
- нужен локальный fallback для `VLM`, `ASR` или image generation
- команда сознательно хочет держать backup demo contour на локальной модели

`Vast.ai` не нужен как базовый путь, если все обязательные модельные вызовы уже закрыты `MWS GPT`.

## Что надо проверить в день старта

- `GET /v1/models` и итоговый список моделей по типам
- успешный text chat на выбранной general-модели
- точный payload для VLM
- точный multipart для ASR
- поведение image generation endpoint
- поддержку function calling или его fallback в backend
- работу `Open WebUI` model picker
- доступ в `GitLab True Tech Arena` без блокеров на push/pull

## Что входит в MVP

### Обязательный путь

| № | Фича | Как реализуем |
| --- | --- | --- |
| 1 | Текстовый чат | `Open WebUI` + `MWS GPT /chat/completions` |
| 2 | Голосовой чат | voice input -> `MWS GPT ASR` -> text answer |
| 3 | Генерация изображений | backend action -> `MWS GPT /images/generations` |
| 4 | Аудиофайлы + ASR | upload -> normalize -> `Whisper` через `MWS GPT` |
| 5 | Изображения (VLM) | image upload -> VLM route через `MWS GPT` |
| 6 | Файлы и ответы по содержимому | parse -> chunk -> embed -> retrieve -> answer with citations |
| 7 | Поиск в интернете | `SearXNG` + backend search tool |
| 8 | Веб-парсинг по ссылке | auto-detect URL -> fetch -> extract -> answer |
| 9 | Долгосрочная память | facts/preferences/project notes в `PostgreSQL + pgvector` |
| 10 | Автовыбор модели | `GPTHub Auto` router с понятными правилами и fallback |
| 11 | Ручной выбор модели | native `Open WebUI` model picker |
| 12 | Markdown и код | native renderer `Open WebUI` |

## Что можно оставить на бонус

- `13. Deep Research`:
  - multi-search
  - multi-URL synthesis
  - citations
- `15. Explainable routing`:
  - badge или trace, почему выбран этот route
- `14. Генерация презентаций`:
  - только после полной стабилизации обязательного пути

## Что исследовать сегодня на созвоне

### Сначала источник истины

- `Open WebUI`: features, functions, RAG, search, HTTPS
- `MWS GPT`: product page, docs, quick start, список моделей, локальные PDF
- официальный `GPTHub` шаблон фич

### Потом быстрый онбординг команды

- русскоязычные материалы по `Open WebUI`
- русскоязычные материалы по `pgvector`
- русскоязычные материалы по `Whisper`
- русскоязычные материалы по `Docker Compose + HTTPS`

### Конкретные вопросы, которые надо закрыть

- какая general-model будет дефолтной по latency/quality
- достаточно ли надёжен function calling, или tools остаются чисто backend-managed
- какой формат memory facts самый простой и полезный
- что именно показываем в видео на 4:30, чтобы не перегрузить сюжет

## План старта 10 апреля по времени

- `12:00–12:30` Сверить финальный текст задачи с этим планом и поправить только обязательные расхождения
- `12:30–13:30` Прогнать live-проверки `MWS GPT` и зафиксировать, что реально работает
- `13:30–14:15` Заморозить архитектуру и user flow
- `14:15–15:00` Раздать зоны ответственности по 5 людям и закрыть GitLab auth
- `15:00–18:00` Поднять skeleton в рабочем репо:
  - `Open WebUI`
  - backend
  - `PostgreSQL`
  - `SearXNG`
  - healthcheck
- `18:00–конец дня` Собрать первый end-to-end сценарий:
  - текстовый чат
  - auto route
  - manual route
  - file upload
  - memory save/retrieve

## Роли на 5 человек

- `Человек 1 — PM / архитектор`:
  - scope freeze
  - владение шаблоном фич
  - архитектурная схема
  - narrative для питча
- `Человек 2 — Open WebUI / frontend`:
  - model picker
  - auto/manual UX
  - upload UX
  - бейдж маршрутизации
  - citations и memory UI
- `Человек 3 — backend / data`:
  - `FastAPI`
  - file и URL ingestion
  - search integration
  - `PostgreSQL + pgvector`
- `Человек 4 — AI / LLM`:
  - клиент `MWS GPT`
  - routing rules
  - prompts
  - ASR / VLM / image generation
  - eval prompts
- `Человек 5 — DevOps / QA / demo`:
  - `Docker Compose`
  - `HTTPS`
  - домен и envs
  - smoke tests
  - запись демо
  - упаковка финальных артефактов

## Какие риски снимаем в первый день

- `GitLab access blocker`: сразу настраиваем SSH key или PAT/password for HTTPS
- `MWS multimodal ambiguity`: проверяем реальные payload'ы до построения UX
- `over-scoping`: фиксируем обязательные фичи до бонусов
- `demo instability`: сначала делаем первый end-to-end flow, потом polish
- `false training path`: сразу запрещаем fine-tuning и LoRA на critical path

## Как будем заполнять GPTHub шаблон фич

### Правила

- отмечаем только то, что реально можно показать в демо
- в колонке `Как и через что работает` всегда пишем:
  - endpoint или service
  - модель
  - где это видно в UI

### Пример стиля заполнения

- `Текстовый чат`: `Open WebUI + MWS GPT /v1/chat/completions, дефолтная general-model, один общий чат`
- `Файлы и ответы`: `upload -> backend parser -> chunking -> embeddings через MWS GPT -> retrieval -> ответ с citations`
- `Автовыбор модели`: `GPTHub Auto backend router выбирает general/code/vision/asr/image route и возвращает объяснимый trace`

К вечеру `10 апреля 2026` команда уже должна иметь черновые формулировки для строк `1–12`.

## Скелет презентации на 10–12 слайдов

1. Проблема: фрагментированные AI-workflows
2. Почему текущие инструменты неудобны в ежедневной работе
3. Решение GPTHub и JTBD
4. End-to-end user flow
5. Архитектура
6. Карта моделей `MWS GPT`
7. Обязательные фичи
8. Память и качество routing
9. Demo scenarios
10. Deployment and run
11. Бизнес-ценность / зачем это реально нужно
12. Дальнейшее развитие

## Как используем GitHub, Figma, Canva и Hugging Face

- `GitHub`: зеркало research/showcase пакета, Markdown, Mermaid и ссылки на источники
- `GitLab True Tech Arena`: канонический submission repository
- `Figma`: перенос архитектурных схем из Mermaid в финальную PDF-схему без изменения логики
- `Canva`: сборка презентации только после фиксации slide outline в этом документе
- `Hugging Face`: model cards и вторичный контекст по моделям, но не runtime-рекомендация для этого трека

## Согласованные интерфейсы

Это целевые публичные интерфейсы для канонического implementation repo:

- `POST /router/chat`
- `POST /memory/extract`
- `POST /memory/search`
- `POST /ingest/document`
- `POST /ingest/url`
- `POST /search/web`
- `POST /audio/transcribe`
- `POST /images/generate`
- `GET /healthz`

Согласованные типы:

- `RouteDecision`
- `MemoryFact`
- `RetrievedSource`
- `AttachmentDescriptor`
- `DemoScenarioResult`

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
- Локальный файл: `C:\Users\ggdro\Downloads\GPTHub шаблон фич (1).xlsx`

### Русскоязычные материалы для быстрого онбординга

- [Open WebUI и BotHub на Habr](https://habr.com/ru/companies/bothub/articles/969952/)
- [10 советов по Open WebUI](https://habr.com/ru/companies/hostkey/articles/843838/)
- [Векторный поиск в PostgreSQL: PGVector, SQLAlchemy и FastAPI](https://habr.com/ru/articles/1006364/)
- [Выбираем векторную БД для RAG](https://habr.com/ru/articles/961088/)
- [Мультитенантная платформа AI-агентов с pgvector](https://habr.com/ru/articles/984638/)
- [Whisper на Habr](https://habr.com/ru/company/ods/blog/692246/)
- [Whisper vs Vosk](https://habr.com/ru/articles/814057/)
- [Бенчмарк ASR на русском](https://habr.com/ru/articles/938438/)
- [Docker Compose + Nginx + SSL паттерн на VPS](https://habr.com/ru/sandbox/219682/)
- [Новость про MWS GPT Model Hub](https://mws.ru/news/mws-cloud-otkryvaet-dostup-k-odnoj-iz-krupnejshih-opensorsnyh-llm-v-mire/)
- [Новость про большие модели и function calling в MWS GPT](https://mws.ru/news/mts-web-services-otkryvaet-dostup-k-sverhbolshim-kitajskim-yazykovym-modelyam-v-servise-mws-gpt/)

### Подтверждённые живые факты

- `GET /v1/models` показал text, code, embeddings, vision, ASR и image-generation группы
- image generation endpoint отвечает
- ASR endpoint существует и валидирует media type
- обычный текстовый чат отвечает
- точный VLM image payload всё ещё требует отдельного spike
