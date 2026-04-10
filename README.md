# GPTHub: исследовательское зеркало

`osirust/hakatonmts` сейчас используется как GitHub-зеркало для трека `GPTHub`: здесь лежат MVP-каркас, командный план, архитектурный пакет и сценарий демо в удобном для просмотра виде.

## Навигация

- [Официальный план GPTHub на 10 апреля 2026](docs/gpthub-official-plan-2026-04-10.md)
- [Архитектурный пакет и Mermaid-схемы](docs/architecture.md)
- [Сценарии демо и точный видеоскрипт на 4:30](docs/demo-scenarios.md)

## Что изучить перед стартом 10 апреля

- `Open WebUI`: ключевые возможности, Functions, RAG, web search, HTTPS/Nginx
- `MWS GPT`: продукт, quick start, список доступных моделей, error codes, локальные PDF
- `Memory/RAG`: `PostgreSQL + pgvector`, retrieval, citations, chunking
- `Hosting`: `Linux VM + Docker Compose + HTTPS`, `Vast.ai` только как запасной путь
- `Артефакты`: архитектурная PDF-схема, шаблон фич `.xlsx`, демо-видео `.mp4`, презентация `.pdf`

## Статус обязательных фич

| Фича | Текущее состояние в этом зеркале |
| --- | --- |
| Текстовый чат | MVP-каркас уже есть, финальный runtime зафиксирован на `MWS GPT` |
| Голосовой чат | Планируется как `voice input + ASR + text response` |
| Генерация изображений | Планируется через `MWS GPT /images/generations` |
| Аудиофайлы + ASR | Запланировано, нужен финальный multipart-check |
| Изображения (VLM) | Запланировано, нужен финальный image payload check |
| Файлы и ответы по содержимому | MVP-каркас уже есть, целевой стек зафиксирован |
| Поиск в интернете | Планируется через `SearXNG` |
| Веб-парсинг по ссылке | Планируется через backend + `trafilatura` |
| Долгосрочная память | MVP-каркас уже есть, целевой стек `PostgreSQL + pgvector` |
| Автовыбор модели | MVP-каркас уже есть, целевая логика `GPTHub Auto Pipe` зафиксирована |
| Ручной выбор модели | Планируется через native `Open WebUI` model picker |
| Markdown и код | Используется native renderer `Open WebUI` |

## Быстрый запуск MVP

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
copy .env.example .env
uvicorn app.main:app --reload
```

Открыть:

- `http://127.0.0.1:8000/docs`

Дополнительные локальные проверки:

```bash
python scripts/bootstrap_demo.py
pytest -q
```

## Заметки по репозиторию

- Канонический репозиторий для сдачи: `True Tech Arena / GitLab`
- Этот GitHub-репозиторий нужен как зеркало для research, архитектуры, demo-planning и MVP-контекста
- Бинарные артефакты на этом этапе здесь не хранятся: архитектура описана через `Mermaid`, а презентация и видео пока существуют как планы
