# GPTHub Demo Scenarios and Video Script

Navigation: [README](../README.md) | [Official plan](gpthub-official-plan-2026-04-10.md) | [Architecture package](architecture.md)

This document is the director's script for the `GPTHub` live demo and the final video submission. It is written to satisfy the official video requirements while keeping the story short, stable, and easy to record.

## Обязательные сцены видео

The video must visibly include:

- application launch and short UI overview
- standard text dialogue
- automatic model or tool selection
- manual model selection
- work with at least one file
- all implemented multimodal scenarios
- long-term memory between messages or sessions
- correct Markdown and code rendering
- extra functionality
- short closing summary

Target duration: `4:30`, not the full `5:00`.

## Порядок показа

1. Launch and overview
2. Standard text chat
3. Automatic routing
4. Manual model selection
5. File Q&A
6. URL/web parsing
7. Voice/audio
8. Image understanding
9. Image generation
10. Long-term memory
11. Markdown and code
12. Extra feature
13. Closing summary

## Видео 4:30 — точный сценарий

### `0:00-0:20` Launch and UI overview

- Open the product from a clean browser tab
- Show the single chat workspace
- Point to:
  - chat input
  - file upload
  - image upload
  - voice input
  - manual model picker
  - auto mode entry

Narrator line:

`Перед вами GPTHub — единое AI-пространство на базе Open WebUI и MWS GPT, где текст, голос, изображения, файлы и веб-сценарии живут в одном чате.`

### `0:20-0:45` Standard text chat

- Ask a general task:
  - `Составь короткий план созвона команды на сегодня.`
- Show a natural text answer

Narrator line:

`Сначала покажем обычный текстовый сценарий. Пользователь работает с одним чатом и не переключается между разными сервисами.`

### `0:45-1:10` Automatic model/tool selection

- Ask a coding or technical question:
  - `Спроектируй FastAPI endpoint для маршрутизации сообщений и верни пример JSON-ответа.`
- Show that auto mode selected a coding route
- Show explainable routing badge or trace

Narrator line:

`В автоматическом режиме GPTHub сам определяет тип задачи и выбирает подходящую модель или инструмент. В этом случае запрос уходит в coding-route, а система объясняет свой выбор.`

### `1:10-1:30` Manual model selection

- Open manual picker
- Select a specific model from the MWS GPT list
- Re-run a short prompt

Narrator line:

`Если пользователю нужен полный контроль, он может вручную выбрать модель и продолжить разговор в том же интерфейсе без потери контекста.`

### `1:30-1:55` File Q&A

- Upload `demo_data/hackathon_rules_excerpt.md` or the real rules PDF
- Ask:
  - `Какие здесь дедлайны и риски для команды?`
- Show cited answer

Narrator line:

`Теперь покажем сценарий работы с документом. Система извлекает содержимое, находит релевантные фрагменты и отвечает по файлу, а не галлюцинирует поверх пустого контекста.`

### `1:55-2:20` URL and web parsing

- Paste a product or documentation URL
- Ask:
  - `Выдели главное с этой страницы и скажи, как это использовать в нашем MVP.`
- Show extracted page-based answer

Narrator line:

`Тот же поток работает и со ссылками. GPTHub извлекает главное содержимое страницы и добавляет его в общий диалоговый контекст.`

### `2:20-2:45` Voice and audio

- Record a short spoken question or upload an audio file
- Show transcript and answer in the same chat

Narrator line:

`Голосовой и аудио-сценарий не уводит пользователя в отдельный режим. Речь автоматически распознаётся, после чего ответ строится в том же чате и с тем же контекстом.`

### `2:45-3:10` Image understanding

- Upload a screenshot or interface image
- Ask:
  - `Что сломано на этом скриншоте и что стоит исправить перед демо?`
- Show VLM answer

Narrator line:

`Для изображений GPTHub переключается на vision-модель и анализирует скриншоты, интерфейсы и визуальные артефакты прямо внутри диалога.`

### `3:10-3:30` Image generation

- Ask:
  - `Сгенерируй простую иллюстрацию для обложки презентации про единый AI workspace.`
- Show returned image in chat

Narrator line:

`Если задача требует не анализа, а создания визуала, система уходит в image-generation route и возвращает результат в тот же поток общения.`

### `3:30-4:00` Long-term memory

- Ask a follow-up based on a previously remembered preference:
  - `Какие ограничения ты должен помнить для нашего демо?`
- Show recall of saved team preferences or project facts

Narrator line:

`Долгосрочная память хранит не весь чат целиком, а полезные факты о пользователе и проекте. Благодаря этому система не теряет важные ограничения между сообщениями и сессиями.`

### `4:00-4:20` Markdown and code

- Ask for a short code block or checklist
- Show fenced code block and Markdown rendering

Narrator line:

`GPTHub корректно отображает Markdown, списки и код, поэтому его можно использовать не только для поиска ответов, но и для рабочих инженерных сценариев.`

### `4:20-4:30` Extra feature and wrap-up

- Show `Deep Research` or explainable routing as the extra feature
- End with a concise summary

Narrator line:

`В качестве дополнительной функции мы показываем research-режим и прозрачную маршрутизацию. Уже сейчас GPTHub объединяет ключевые повседневные AI-сценарии в одном интерфейсе и остаётся удобным для реальной командной работы.`

## Что говорит диктор

Narration style:

- calm
- technical but not overloaded
- always tie a feature back to user value
- avoid saying `мы еще не успели` in the middle of the main demo

Narration rules:

- explain what the user is doing
- explain what the system is choosing
- explain why this is useful
- keep each explanation to one sentence when possible

## Какие данные подготовить

- `demo_data/hackathon_rules_excerpt.md` or a safe PDF with deadlines
- one short engineering prompt
- one interface screenshot
- one short audio file or a tested voice-input path
- one safe URL for parsing
- one memory fact prepared in advance
- one image-generation prompt

All demo data should be:

- synthetic or non-sensitive
- reproducible
- easy to explain in one sentence

## Где показать auto/manual mode

### Auto mode

- use a coding prompt right after a plain text example
- visibly show that the system selected a different route
- surface the routing explanation in the UI if available

### Manual mode

- open the model picker
- select one concrete MWS GPT model
- run a short prompt to prove the override is real

## Где показать память

- save one preference or project constraint before the recording
- ask a recall question after several unrelated actions
- keep the memory item short and obvious so the jury notices it immediately

Recommended fact:

- `Наша команда хочет dry run до 13 апреля и предпочитает максимально стабильный MVP без лишних фич.`

## Где показать файл

- use a rules or policy document
- ask for:
  - deadlines
  - risks
  - obligations
- make sure the answer references retrieved file content, not generic advice

## Где показать voice/audio/image

- voice/audio:
  - one short spoken or uploaded question
  - show transcript before the answer if possible
- image:
  - use a screenshot that has a clear issue
  - ask for diagnosis and next action
- image generation:
  - use a prompt relevant to the product story, not an unrelated picture

## Где показать markdown/code

- ask for a compact code snippet or structured checklist
- prefer a response with:
  - heading
  - bullet list
  - fenced code block

Good prompt:

- `Верни короткий Markdown-план и пример JSON-ответа для /router/chat.`

## Где показать extra feature

Recommended extra feature:

- `Deep Research`

Fallback extra feature:

- explainable routing

Do not try to show both if it makes the demo slower or unstable.

## Demo acceptance checklist

- [ ] UI is visible and readable
- [ ] voiceover is clear and without background noise
- [ ] app launch is shown live
- [ ] ordinary text chat is shown
- [ ] auto-routing is shown
- [ ] manual model selection is shown
- [ ] file scenario is shown
- [ ] URL/web scenario is shown
- [ ] voice or audio scenario is shown
- [ ] image/VLM scenario is shown
- [ ] image generation is shown
- [ ] memory is shown
- [ ] Markdown and code are shown
- [ ] extra feature is shown
- [ ] closing summary is shown
- [ ] total duration is under `5:00`

## Источники

### Source of truth

- [Open WebUI repo](https://github.com/open-webui/open-webui)
- [Open WebUI Features](https://docs.openwebui.com/features/)
- [Open WebUI RAG](https://docs.openwebui.com/features/chat-conversations/rag/)
- [Open WebUI Agentic Search](https://docs.openwebui.com/features/chat-conversations/web-search/agentic-search/)
- [MWS GPT product page](https://mws.ru/services/mws-gpt/)
- [MWS GPT docs](https://mws.ru/docs/cloud-platform/gpt/)
- Local file: `C:\Users\ggdro\Downloads\API Документация MWS GPT.pdf`
- Local file: `C:\Users\ggdro\Downloads\Расширенная документация MWS GPT.pdf`
- Local file: `C:\Users\ggdro\Downloads\GPTHub шаблон фич (1).xlsx`

### Russian onboarding materials

- [Open WebUI и BotHub на Habr](https://habr.com/ru/companies/bothub/articles/969952/)
- [10 советов по Open WebUI](https://habr.com/ru/companies/hostkey/articles/843838/)
- [Whisper на Habr](https://habr.com/ru/company/ods/blog/692246/)
- [Whisper vs Vosk](https://habr.com/ru/articles/814057/)
- [Бенчмарк ASR на русском](https://habr.com/ru/articles/938438/)

### Live-confirmed facts

- text-only chat works through `MWS GPT`
- image generation endpoint responds
- ASR endpoint exists and validates media type
- the exact VLM image payload still needs final verification
