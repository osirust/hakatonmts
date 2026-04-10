# GPTHub Hackathon Research + MVP Repository

Этот репозиторий теперь выполняет две роли:

- хранит текущий MVP-каркас для трека `GPTHub`;
- служит рабочим исследовательским документом по всем трем задачам хакатона.

Актуальный официальный план старта по задаче от `10 апреля 2026` вынесен отдельно сюда:

- [Официальный план старта GPTHub от 10 апреля 2026](/E:/хакатон/мтс/docs/gpthub-official-plan-2026-04-10.md)

Текущий код в репозитории реализует именно `GPTHub MVP`. Исследование по `LocalScript` и `WikiLive` включено ниже, чтобы команда могла быстро принять решение, не дергая материалы по кругу.

## 1. Ключевые даты и жесткие ограничения

- Регистрация: до `10 апреля 2026`, `10:00`, Москва.
- Публикация задач и критериев: `10 апреля 2026`, `12:00`, Москва.
- Загрузка решения: до `15 апреля 2026`, `10:00`, Москва.
- Публикация финалистов: до `18 апреля 2026`, `18:00`.
- Оффлайн-финал: `24 апреля 2026`, Москва.
- Размер команды: `2-5` человек.
- Для сдачи нужны: `код`, `работающий продукт`, `презентация`.
- Для кейса `MWS GPT / GPTHub` дополнительно нужен `demo-video`.
- Победители передают исключительные права организатору через капитана команды.
- В демо нельзя использовать реальные чужие персональные данные и спорный по правам контент.

Практический вывод:

- До `15 апреля 2026`, `10:00` нужно иметь не "идеальный продукт", а `стабильный MVP + понятную демку + презентацию`.
- После `10 апреля`, `12:00` нельзя позволить себе длинную фазу "исследуем еще". С этого момента идет только `scope freeze + сборка + polish`.

## 2. Почему основной выбор - GPTHub

Из трех задач наиболее реалистичный путь к сильной сдаче за 5 дней - это `GPTHub`.

Почему:

- задача сразу дает яркий демо-эффект: чат, документы, голос, изображения, маршрутизация моделей;
- можно опереться на готовый UI в `Open WebUI`, а не писать весь продукт с нуля;
- архитектура напрямую совпадает с тем, что MWS уже публично показывает про `MWS GPT`: multi-model, function calling, agent-like behavior, чат-интерфейс;
- команда из 5 человек может разделить работу без сильных блокеров между frontend, backend, ML и demo;
- даже без полного доступа к MWS GPT можно прототипировать на локальных моделях и переключиться на MWS-compatible provider позже.

Почему не `LocalScript` как основной путь:

- очень сильная инженерная задача, но качество решения завязано на реальную генерацию `Lua`, строгую валидацию и локальный inference;
- нужен хороший eval-контур, иначе на демо можно показать "агента", который красиво рассуждает, но нестабильно пишет код;
- это отличный резервный трек, если в официальных критериях будет сильный упор на полную локальность и безопасность.

Почему не `WikiLive` как основной путь:

- продуктово красиво, но realtime-редактор + таблицы + совместная работа + хороший UX за 5 дней - это очень рискованная комбинация;
- если сделать сырой editor experience, жюри увидит именно это, а не архитектурную глубину;
- этот трек хорош для команды, где сильнейшая сторона - `frontend/editor/collaboration`, а не LLM.

## 3. Сравнение всех задач

| Критерий | GPTHub | LocalScript | WikiLive |
| --- | --- | --- | --- |
| Что строим | Единый AI workspace | Локальный Lua code agent | Wiki + tables + collaboration |
| Демонстрационная сила | Очень высокая | Высокая для техжюри | Высокая для продуктового жюри |
| Риск по срокам | Средний | Средне-высокий | Высокий |
| Зависимость от GPU | Средняя | Высокая | Низкая-средняя |
| Где можно ускориться готовыми решениями | Open WebUI, vLLM, pgvector, STT/TTS | llama.cpp, vLLM, luacheck, PEFT | Tiptap, Yjs, Hocuspocus |
| Что опасно | Перегрузить MVP фичами | Переоценить качество локальной модели | Утонуть в редакторе и коллаборации |
| Подход для этой команды | Лучший | Резервный | Альтернативный |

## 4. Подробное исследование по каждому треку

### 4.1. GPTHub: единое окно для всех AI-задач

#### Что реально нужно показать

- единый чат для нескольких типов задач;
- автоматический выбор модели под тип запроса;
- работа с файлами и ответ по документам;
- базовая долгосрочная память;
- хотя бы один мультимодальный сценарий: `изображение` или `голос`;
- понятное live-demo, где видно, что продукт "умнее обычного чата".

#### Какая архитектура лучше всего подходит

- `Frontend`: `Open WebUI` как основной интерфейс.
- `Backend`: `FastAPI`.
- `Routing`: отдельный router service.
- `Memory`: `PostgreSQL + pgvector`.
- `LLM serving`: `vLLM` как основной сервер для серьезных GPU, `Ollama` или `llama.cpp` как локальный fallback.
- `Vision`: `Qwen2.5-VL-7B-Instruct`.
- `Code`: `Qwen2.5-Coder-7B-Instruct` или `DeepSeek-Coder-V2-Lite-Instruct`.
- `STT`: `faster-whisper`.
- `TTS`: `Kokoro Web` или другой OpenAI-compatible TTS endpoint.

#### Что нужно обязательно уметь команде

- `Python + FastAPI`
- `Docker + Linux`
- `LLM inference` и OpenAI-compatible endpoints
- `RAG`, embeddings, vector search
- `prompting`, routing, structured outputs
- `frontend integration` через Open WebUI functions/pipes
- `audio/image ingestion`
- `demo engineering`

#### Что не нужно делать в MVP

- не писать свой чат-интерфейс с нуля;
- не обещать полноценный enterprise SSO;
- не обучать большую модель с нуля;
- не строить сложный multi-agent orchestration, если router решает задачу проще;
- не тащить 5 моделей одновременно, если для демо достаточно 3 ролей: `general`, `code`, `vision`.

#### Что особенно понравится жюри

- запрос по правилам/политике и ответ с дедлайнами и рисками;
- переключение на code-модель при инженерном вопросе;
- анализ скриншота ошибки или интерфейса;
- память о предпочтениях команды;
- аккуратное объяснение, почему выбран именно этот model route.

### 4.2. LocalScript: локальная агентская система для генерации Lua-кода

#### Что реально нужно показать

- локальный inference без внешних SaaS-запросов;
- генерацию `Lua` под задачу;
- автоматическую проверку и повторную попытку, если код не проходит валидацию;
- pipeline: `plan -> generate -> lint/test -> repair -> final answer`.

#### Какая архитектура подходит

- `Frontend`: минимальный web UI или CLI + простая web shell.
- `Backend`: `FastAPI` или `Python orchestration service`.
- `Inference`: `vLLM`, `llama.cpp` или `Ollama`.
- `Code validation`: `luacheck`, `lua`, `busted`.
- `Structured generation`: JSON schema / grammar / constrained decoding.
- `Sandbox`: Docker container для запуска проверок.

#### Что нужно обязательно уметь

- `Python orchestration`
- локальный inference и quantization
- `Lua` ecosystem
- sandboxing и безопасный запуск кода
- автоматическая валидация
- synthetic evals и benchmark prompts

#### Лучшие библиотеки и инструменты

- `vLLM`
- `llama.cpp`
- `Ollama`
- `Transformers`
- `PEFT`, `bitsandbytes`, `Unsloth`, `Accelerate`
- `luacheck`
- `busted`
- `tree-sitter-lua`
- `outlines` или grammar-based generation

#### Главный риск

- красивый агент без реальной надежности.

Здесь нужен не просто "chat about code", а стабильная цепочка:

1. понять задачу;
2. выдать Lua;
3. проверить;
4. исправить;
5. вернуть итог.

Если этой цепочки нет, решение будет выглядеть сыро.

### 4.3. WikiLive: живые таблицы в тексте

#### Что реально нужно показать

- единое пространство, где текст и таблицы живут вместе;
- редактирование без ощущения "это отдельный spreadsheet";
- хотя бы базовую совместную работу;
- хороший UX, потому что этот трек визуально оценивается сильнее остальных.

#### Какая архитектура подходит

- `Frontend`: `Next.js` / `React`.
- `Editor`: `Tiptap` или `Lexical` на базе ProseMirror/Editor framework.
- `Collaboration`: `Yjs + Hocuspocus` или аналогичный WebSocket backend.
- `Tables`: собственные блоки поверх editor schema, либо интеграция таблиц с контролируемым state.
- `Backend`: `FastAPI` или `Node.js`, если команда сильнее в JS.
- `Storage`: `PostgreSQL`.

#### Что нужно обязательно уметь

- `React / TypeScript`
- editor internals
- realtime collaboration
- conflict resolution
- UX/UI
- таблицы и их связь с текстом

#### Лучшие библиотеки и инструменты

- `Tiptap`
- `Yjs`
- `Hocuspocus`
- `TanStack Table`
- `AG Grid` если нужна мощная таблица, но это тяжелее
- `PostgreSQL`
- `WebSocket`

#### Главный риск

- сделать "еще один редактор", где таблица живет отдельно от текста, а не как единый инструмент.

## 5. Точные навыки, которые нужны команде

Ниже не "общие слова", а именно навыки, без которых работа будет тормозить.

### 5.1. Общие навыки для всей команды

- читать критерии и быстро резать scope;
- работать по фичам, а не по "идеальным архитектурам";
- готовить демо-историю, а не только код;
- держать один truth source по задачам, ролям и дедлайнам;
- быстро собирать синтетические/обезличенные demo-data.

### 5.2. Навыки капитана / PM / архитектора

- decomposition задач;
- постановка приоритетов;
- решение trade-offs за минуты, а не за часы;
- сбор презентации;
- репетиция 5-минутного питча;
- контроль того, что продукт запускается end-to-end.

### 5.3. Навыки backend / data инженера

- `FastAPI`
- `Pydantic`
- `SQLAlchemy`
- `PostgreSQL`
- `pgvector`
- ingestion файлов
- API contracts
- logging / observability
- auth stub и session context

### 5.4. Навыки ML / LLM инженера

- `vLLM`, `Transformers`, `Ollama`, `llama.cpp`
- quantization basics
- embeddings / reranking
- routing logic
- prompt design
- eval prompts
- latency / VRAM budgeting
- STT / TTS / vision model integration

### 5.5. Навыки frontend / integration инженера

- `Open WebUI` integration или `React/Next.js`, если трек другой
- адаптация UI под demo flow
- file upload UX
- chat presets
- подключение backend endpoints
- обработка ошибок в UI

### 5.6. Навыки DevOps / infra инженера

- `Docker`
- `docker compose`
- Linux shell
- GPU runtime basics
- SSH
- деплой на удаленную GPU-машину
- загрузка моделей и кешей
- backup артефактов перед дедлайном

### 5.7. Навыки demo / QA инженера

- smoke tests
- bug bash
- запись демо-видео
- сбор stable сценария
- подготовка fallback плана, если одна модель упадет

## 6. Какие библиотеки и инструменты реально стоит использовать

### 6.1. База для GPTHub

- `Open WebUI` - UI и интеграция multi-model chat.
- `FastAPI` - orchestration API.
- `SQLAlchemy` + `PostgreSQL` - storage.
- `pgvector` - память и retrieval.
- `vLLM` - лучший выбор для производительного serving.
- `Ollama` - быстрый fallback для локальных моделей.
- `Qwen2.5-Coder-7B-Instruct` - code route.
- `Qwen2.5-VL-7B-Instruct` - vision route.
- `DeepSeek-Coder-V2-Lite-Instruct` - альтернатива для code route.
- `faster-whisper` - локальный STT.
- `pypdf` / `PyMuPDF` / `docling` - документы.
- `httpx` - интеграции.
- `Kokoro Web` - TTS endpoint.

### 6.2. База для LocalScript

- `vLLM` или `llama.cpp`
- `Transformers`
- `PEFT`
- `bitsandbytes`
- `Unsloth`
- `luacheck`
- `busted`
- `tree-sitter-lua`
- `docker` для sandbox

### 6.3. База для WikiLive

- `Next.js`
- `TypeScript`
- `Tiptap`
- `Yjs`
- `Hocuspocus`
- `TanStack Table`
- `PostgreSQL`
- `WebSocket`

### 6.4. Что считаю "очень сильными библиотеками", которые можно использовать

- `vLLM` для высокопроизводительного inference;
- `llama.cpp` для GGUF и очень дешевого локального inference;
- `PEFT + bitsandbytes + Unsloth` для быстрого LoRA/QLoRA fine-tuning;
- `faster-whisper` для качественного локального STT;
- `FlashAttention 2` там, где модель и стек это поддерживают;
- `Open WebUI` как ускоритель разработки интерфейса;
- `Yjs` как очень сильную базу для realtime-синхронизации;
- `pgvector` для понятного и быстрого RAG-memory слоя.

### 6.5. Что из обучения реально имеет смысл на хакатоне

Для этого хакатона нужно очень трезво относиться к слову "обучение".

Что имеет смысл:

- `LoRA/QLoRA` на небольшой 7B code-модели, если идете в `LocalScript`;
- дообучение легкого классификатора/router, если хотите формализовать маршрутизацию;
- построение маленького eval-набора и автоматического benchmark-контурa;
- instruction tuning на узкой синтетике только если у вас уже есть готовый pipeline.

Что обычно не имеет смысла:

- full fine-tuning большой модели с нуля;
- долгий dataset cleaning на несколько дней;
- обучение ради самого факта обучения, если демо-эффект и качество можно получить сильным prompting + routing + validation.

Практический вывод:

- для `GPTHub` обучение не является критическим путем;
- для `LocalScript` допустим только `очень легкий adapter tuning`, если базовая модель уже умеет писать код и вам нужно дотянуть именно `Lua`-специфику;
- для `WikiLive` обучение вообще вторично, там выигрыш приносит интерфейс и collaboration.

## 7. GPU и Vast.ai: что брать и как думать

Да, `Vast.ai` подходит для этого хакатона. Для нас это полезно по двум причинам:

- можно быстро взять сильную GPU без долгого онбординга;
- можно разделить контуры: одна машина под inference/demo, другая под эксперименты и LoRA.

### 7.1. Что подтверждается по Vast.ai

По документации Vast.ai:

- инстансы бывают `On-demand`, `Reserved` и `Interruptible`;
- для time-sensitive задач лучше `On-demand`;
- для длинных прогонов нужно смотреть `host reliability` и `maximum duration`;
- Vast использует `templates`, и их лучше брать из рекомендованных;
- для `PyTorch` Vast рекомендует минимум `50GB` диска и сеть `>100 Mbps`;
- для `RTX 5 series` Vast прямо пишет, что нужна совместимость с `CUDA 12.8` и `PyTorch 2.7+`, и лучше не ломать рекомендованный docker image.

Практический вывод:

- на `10-15 апреля` под хакатон лучше брать `On-demand`, не `Interruptible`;
- для `RTX 5090` и других `RTX 5xxx` не меняем образ без необходимости;
- до аренды сразу проверяем `duration`, `uptime`, `disk`, `RAM`, `internet`, `verified host`.

### 7.2. Примерные ориентиры по картам на Vast.ai

Ниже не "точные обещания на любую минуту", а ориентиры по состоянию на `6 апреля 2026`.
Это именно отправные точки для планирования бюджета; реальные офферы на Vast.ai надо перепроверять в момент аренды.

По агрегатору `ComputePrices` для Vast.ai были видны стартовые предложения:

- `RTX 3090 24GB` - от `~$0.12/час`
- `RTX 4090 24GB` - от `~$0.24/час`
- `RTX 5090 32GB` - от `~$0.30/час`
- `A40 48GB` - от `~$0.32/час`
- `A100 PCIe 40GB` - от `~$0.29/час`

Важно:

- это `starting prices`, а не "средняя честная цена";
- на marketplace критичны не только доллары в час, но и качество хоста;
- слишком дешевый инстанс без нормального CPU/RAM/SSD или с плохой сетью может убить весь выигрыш.

### 7.3. Какие GPU разумно брать под наши задачи

#### Для GPTHub

Минимально комфортно:

- `RTX 4090 24GB`
- `RTX 5090 32GB`
- `A40 48GB`

Лучший баланс:

- `RTX 5090 32GB`
- `A40 48GB`
- `L40 / L40S`

Премиум, если нужен запас:

- `A100 80GB`
- `H100 80GB`
- `H200`

#### Для LocalScript

Минимально комфортно:

- `RTX 4090 24GB`
- `RTX 5090 32GB`

Если хотите делать LoRA или держать несколько локальных ролей:

- `A40 48GB`
- `A6000 / RTX 6000 Ada / RTX 6000 Pro`
- `A100 80GB`

#### Для WikiLive

GPU почти не определяет успех. Если там появится AI-функция, хватит:

- `RTX 3090`
- `RTX 4090`
- `A40`

Основной риск там не в железе, а в realtime UX.

### 7.4. Как сопоставлять карты с реальными задачами

Это инженерная оценка, а не официальная таблица вендора. Точный расход VRAM зависит от quantization, batch size, context length и concurrency.

- `24GB VRAM`
  - хорошо для 7B-моделей, quantized 14B, code route, базового vision route;
  - хватит для hackathon demo почти всегда.
- `32GB VRAM`
  - удобнее для `Qwen2.5-VL-7B`, длинных контекстов, параллельных запросов и запасов на batching;
  - очень хороший sweet spot.
- `48GB VRAM`
  - комфортный прод-демо уровень;
  - безопаснее для multimodal, reranking, embeddings и serving нескольких моделей.
- `80GB VRAM`
  - уже можно не экономить на каждом токене;
  - удобно для 14B+, больших контекстов, LoRA-экспериментов и более "спокойного" demo-контура.

### 7.5. Что я бы рекомендовал нашей команде

Если идем в `GPTHub`:

- `1 x RTX 5090 32GB` или `1 x A40 48GB` под основной inference/demo;
- при наличии бюджета второй более дешевый инстанс под эксперименты и прогон eval/prompts;
- если бюджет не жмет, брать `A100 80GB` только если реально планируете много мультимодальности, много параллельности или LoRA.

### 7.7. Какой training plan разумен на Vast.ai

Если вы все же хотите использовать хорошие GPU именно для обучения, а не только для inference:

- для `GPTHub`:
  - не обучать основную модель;
  - максимум сделать оффлайн eval, embeddings benchmark, router calibration;
  - хороший GPU здесь нужен скорее для мультимодального serving и скорости демо.
- для `LocalScript`:
  - можно собрать небольшой датасет `instruction -> Lua solution -> tests`;
  - сделать `LoRA/QLoRA` на 7B code-модели;
  - после этого обязательно гонять `luacheck` и тесты, а не надеяться только на loss.
- для `WikiLive`:
  - обучение почти не нужно;
  - если и делать AI-часть, то лучше retrieval/summarization поверх готовой модели.

Самое здравое правило:

- сначала добиться strong baseline без обучения;
- только потом тратить GPU-часы на adapter tuning, если baseline уже упирается в конкретный недостаток модели.

Если идем в `LocalScript`:

- минимум `RTX 4090 24GB`;
- лучше `RTX 5090 32GB` или `A40 48GB`;
- если будет дообучение, то `A100 80GB` даст гораздо более спокойный контур.

### 7.6. Как именно выбирать инстанс на Vast.ai

1. Идем в поиск Vast.ai.
2. Выбираем `On-demand`.
3. Берем рекомендованный `PyTorch` или `LLM inference` template.
4. Для `RTX 5xxx` не ломаем рекомендованный образ, чтобы сохранить `CUDA 12.8` совместимость.
5. Фильтруем:
   - нужную GPU
   - `disk >= 80GB`
   - нормальную `RAM`
   - `internet > 100 Mbps`
   - хороший host reliability
   - достаточный max duration
6. Сразу после запуска проверяем:
   - `nvidia-smi`
   - `torch.cuda.is_available()`
   - скорость диска
   - скорость скачивания модели
7. Только после этого начинаем тянуть большие веса и датасеты.

## 8. Что делать по дням, начиная с 10 апреля

Ниже план специально написан как боевой сценарий, а не как "примерное видение".

### 10 апреля, 10:00-12:00

- закрываем состав команды;
- подтверждаем капитана;
- создаем единый task board;
- фиксируем репозиторий, роли, каналы связи, владельцев блоков;
- готовим шаблон презентации и шаблон demo script еще до публикации кейса.

### 10 апреля, 12:00-13:00

- читаем официальный кейс и критерии построчно;
- выписываем в один документ:
  - обязательные deliverables
  - критерии оценки
  - запрещенные/обязательные ограничения
  - что реально можно не делать
- выбираем одну главную demo-story.

### 10 апреля, 13:00-14:00

- делаем `scope freeze`;
- режем все, что не влияет на критерии и demo;
- финально подтверждаем, что идем в `GPTHub`, если в критериях не случилось радикального сюрприза.

### 10 апреля, 14:00-18:00

- поднимаем базовый контур:
  - backend
  - storage
  - router
  - Open WebUI integration
- поднимаем первую модель под `general` и первую модель под `code`;
- подготавливаем один документ для RAG-демо;
- проверяем, что system вообще отвечает end-to-end.

### 10 апреля, вечер

- собираем список blocker'ов;
- арендуем рабочую GPU на Vast.ai;
- скачиваем основные модели ночью;
- не делаем UI polish, пока не работает backbone.

### 11 апреля

Фокус дня: `end-to-end MVP`.

- роутер должен отличать `general`, `code`, `rag`, `vision`;
- должна работать загрузка документа;
- должны работать ответы по документу;
- должна быть первая версия памяти;
- готовим checkpoint к созвону с экспертами;
- собираем 10-15 эталонных промптов для регрессии.

### 12 апреля

Фокус дня: `multimodality + reliability`.

- подключаем `vision`;
- подключаем `STT`;
- делаем fallback, если одна модель недоступна;
- стабилизируем latency;
- улучшаем citations по документам;
- убираем все, что ломает demo flow.

### 13 апреля

Фокус дня: `demo first`.

- прогоняем 3 главных сценария от начала до конца;
- пишем презентацию;
- делаем dry run;
- фиксируем слабые места live-demo;
- если памяти/latency не хватает, упрощаем, а не героически "допиливаем все".

### 14 апреля

Фокус дня: `feature freeze`.

- никакой новой архитектуры;
- только:
  - фиксы
  - стабильность
  - презентация
  - запись demo-video
  - упаковка репозитория
  - финальная ссылка на running product

### 15 апреля, до 10:00

- последняя smoke-проверка;
- загрузка:
  - презентации
  - ссылки на код
  - ссылки на работающий продукт
  - demo-video
- после загрузки не меняем критические части системы без крайней необходимости.

### 15-18 апреля

- только polish;
- rehearsal;
- подготовка ответов на вопросы жюри;
- быстрые фиксы по latency/UX/demo stability.

### 18-24 апреля

Если вы в финале:

- сокращаем историю до `5 минут` показа;
- оставляем только самое убедительное;
- готовим 3-5 ожидаемых вопросов и короткие ответы;
- репетируем оффлайн-питч.

## 9. Детальный план для команды из 5 человек

### Роль 1. Капитан / PM / архитектор

- держит критерии и scope;
- решает, что вырезаем;
- собирает презентацию;
- следит за дедлайнами и story;
- ведет итоговую сборку.

### Роль 2. Backend / data

- API
- ingestion
- storage
- memory
- pgvector
- observability

### Роль 3. ML / routing

- модели
- vLLM/Ollama
- prompts
- router
- eval set
- vision/STT/TTS

### Роль 4. Open WebUI / frontend / integration

- UI
- presets
- flows
- file UX
- pipe/functions
- demo polish

### Роль 5. DevOps / QA / demo

- Vast.ai instance
- Docker
- model download
- smoke tests
- запись видео
- demo script

## 10. Что не надо делать 10 апреля

- не строить финальную архитектуру "на годы";
- не уходить в full fine-tuning без доказанной необходимости;
- не параллелить три трека;
- не делать собственный chat frontend, если Open WebUI уже решает 70% задачи;
- не тратить полдня на брендинг, пока не работает базовый сценарий;
- не брать `Interruptible` инстанс под критический demo-контур.

## 11. Что уже реализовано в этом репозитории

Сейчас кодовая база покрывает базовый MVP для `GPTHub`.

Уже есть:

- `POST /router/chat`
- `POST /memory/extract`
- `POST /memory/search`
- `POST /ingest/document`
- `POST /ingest/image`
- `POST /audio/transcribe`
- локальный router `general / code / vision / rag`
- память на deterministic embeddings
- RAG по документам
- Open WebUI pipe
- demo scenarios
- тесты

Ключевые файлы:

- [app/main.py](/E:/хакатон/мтс/app/main.py)
- [app/api/routes.py](/E:/хакатон/мтс/app/api/routes.py)
- [app/services/chat.py](/E:/хакатон/мтс/app/services/chat.py)
- [app/services/routing.py](/E:/хакатон/мтс/app/services/routing.py)
- [open_webui/functions/gpthub_router_pipe.py](/E:/хакатон/мтс/open_webui/functions/gpthub_router_pipe.py)
- [infra/docker-compose.yml](/E:/хакатон/мтс/infra/docker-compose.yml)

## 12. Быстрый запуск текущего MVP

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -e .[dev]
copy .env.example .env
uvicorn app.main:app --reload
```

Открыть:

- `http://127.0.0.1:8000/docs`

Подготовить demo-данные:

```bash
python scripts/bootstrap_demo.py
```

Запустить тесты:

```bash
pytest -q
```

## 13. Локальный smoke flow

### 13.1. Ingest документа

```bash
curl -X POST "http://127.0.0.1:8000/ingest/document?user_id=demo&project_id=hack" ^
  -H "accept: application/json" ^
  -H "Content-Type: multipart/form-data" ^
  -F "file=@demo_data/hackathon_rules_excerpt.md;type=text/markdown"
```

### 13.2. Вопрос по документу

```bash
curl -X POST "http://127.0.0.1:8000/router/chat" ^
  -H "Content-Type: application/json" ^
  -d "{\"user_id\":\"demo\",\"project_id\":\"hack\",\"messages\":[{\"role\":\"user\",\"content\":\"What deadlines and risks are in the rules PDF?\"}]}"
```

### 13.3. Извлечение памяти

```bash
curl -X POST "http://127.0.0.1:8000/memory/extract" ^
  -H "Content-Type: application/json" ^
  -d "{\"user_id\":\"demo\",\"project_id\":\"hack\",\"messages\":[{\"role\":\"user\",\"content\":\"Remember that our team prefers local models and needs a 5 slide dry run by April 13.\"}]}"
```

## 14. Docker deployment target

В текущей локальной среде `docker` не установлен, поэтому runtime-подъем здесь не проверялся. Но deployment scaffold уже подготовлен:

- [infra/docker-compose.yml](/E:/хакатон/мтс/infra/docker-compose.yml)
- [infra/api.Dockerfile](/E:/хакатон/мтс/infra/api.Dockerfile)

## 15. Источники

### Хакатон и MWS

- [Правила хакатона](/C:/Users/ggdro/Downloads/Приложение_1_Правила_проведения_внешнего_Хакатона_True_Tech_Hack%20(3).pdf)
- [Политика MWS по персональным данным](/C:/Users/ggdro/Downloads/1772460823363-qrrp5o-mws_policy_personal_data.pdf)
- [MWS GPT](https://mws.ru/services/mws-gpt/)
- [MWS Octapi](https://mws.ru/dev-tools/octapi/)
- [MWS Tables](https://mws.ru/dev-tools/mws-tables/)
- [Новость MWS GPT про multi-LLM, function calling и agent architecture](https://mws.ru/news/mts-web-services-otkryvaet-dostup-k-sverhbolshim-kitajskim-yazykovym-modelyam-v-servise-mws-gpt/)

### Open-source и модели

- [Open WebUI Features](https://docs.openwebui.com/features/)
- [Open WebUI Pipes](https://docs.openwebui.com/features/extensibility/pipelines/pipes/)
- [Open WebUI Pipe Function](https://docs.openwebui.com/features/extensibility/plugin/functions/pipe/)
- [Open WebUI RAG](https://docs.openwebui.com/features/chat-conversations/rag/)
- [Open WebUI vLLM provider guide](https://docs.openwebui.com/getting-started/quick-start/connect-a-provider/starting-with-vllm/)
- [vLLM docs](https://docs.vllm.ai/en/latest/)
- [Qwen2.5-Coder-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct)
- [Qwen2.5-VL-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct)
- [DeepSeek-Coder-V2-Lite-Instruct](https://huggingface.co/deepseek-ai/DeepSeek-Coder-V2-Lite-Instruct)
- [llama.cpp](https://github.com/ggml-org/llama.cpp)
- [faster-whisper](https://github.com/SYSTRAN/faster-whisper)

### Vast.ai и GPU

- [Vast.ai Instances Overview](https://docs.vast.ai/documentation/instances/overview)
- [Vast.ai Instance Types](https://docs.vast.ai/documentation/instances/choosing/instance-types)
- [Vast.ai Choosing Templates](https://docs.vast.ai/documentation/instances/choosing/templates)
- [Vast.ai PyTorch guide](https://docs.vast.ai/pytorch)
- [Vast.ai RTX 5 Series guide](https://docs.vast.ai/rtx-5-series)
- [ComputePrices Vast.ai page, prices updated April 6, 2026](https://computeprices.com/providers/vast)

## 16. Что делать следующим сообщением

Самые полезные следующие шаги отсюда:

1. Подключить реальный provider вместо mock и собрать первый настоящий demo contour.
2. Подготовить `Vast.ai` bootstrap scripts под выбранную карту.
3. Расширить README в отдельные чеклисты для каждого участника команды.
4. Сразу сделать outline презентации на 10 слайдов и сценарий demo-video.
