# Sherlock Story Finder API

A small FastAPI project that helps identify Sherlock Holmes stories by vague plot descriptions, clues, keywords, or mood.

The project can search through a local curated dataset and optionally use Open Library as an external source.

## Features

- Match Sherlock Holmes stories by plot clues
- Support for English and Russian queries
- Clean English output for match results
- Local curated dataset of Sherlock Holmes stories
- Optional external search through Open Library
- Cached external search results
- Source modes: `local`, `external`, `all`
- Vibe-based matching, for example `creepy`, `gothic`, `cozy`, `adventure`
- Vibe filters through API and console mode
- FastAPI REST API
- Console interface
- Docker Compose setup
- Automated tests with pytest

## Tech Stack

- Python
- FastAPI
- Pydantic
- Requests
- pytest
- Docker Compose
- Open Library API

## Project Structure

```text
sherlock_story_finder_ru/
├── app/
│   ├── api.py
│   ├── cases.py
│   ├── external_cache.py
│   ├── external_sources.py
│   ├── main.py
│   ├── matcher.py
│   └── vibes.py
├── data/
│   ├── cases.json
│   └── import_titles.txt
├── scripts/
│   ├── enrich_english_cases.py
│   ├── enrich_vibes.py
│   └── import_openlibrary.py
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Installation

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

For Linux/macOS activation:

```bash
source .venv/bin/activate
```

## Run Console App

```bash
python -m app.main
```

Example:

```text
Sherlock Story Finder
Describe a Sherlock Holmes case: snake whistle night
Optional vibe filter, for example creepy/cozy/adventure:

Possible matches:
1. Пёстрая лента (The Adventure of the Speckled Band) — similarity: 100%
   Clues: night, snake, whistle
   Vibes: creepy, dangerous, mystery
   Explanation: Matched clues: night, snake, whistle.
   Summary: A case about a mysterious death, a whistle at night, and a hidden danger inside a room.
```

## Run API Locally

```bash
python -m uvicorn app.api:app --host 127.0.0.1 --port 8000 --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Run with Docker Compose

```bash
docker compose up --build
```

API will be available at:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Stop containers:

```bash
docker compose down
```

Run tests in Docker Compose:

```bash
docker compose --profile test run --rm tests
```

Note: Docker requires access to the base Python image used in the Dockerfile.

## API Endpoints

### Root

```http
GET /
```

Returns a simple status message.

### List cases

```http
GET /cases
```

Returns all local Sherlock Holmes case cards.

### Get case by id

```http
GET /cases/{case_id}
```

Example:

```http
GET /cases/hound_of_baskervilles
```

### List vibes

```http
GET /vibes
```

Returns all available vibe tags from the local dataset.

### Match story

```http
POST /match
```

Request body:

```json
{
  "query": "snake whistle night"
}
```

Optional query parameters:

```text
limit=3
source=local | external | all
vibe=creepy
use_cache=true
```

Examples:

```http
POST /match?source=local
POST /match?source=external
POST /match?source=all
POST /match?source=local&vibe=creepy
POST /match?source=all&vibe=creepy&use_cache=true
```

Example response:

```json
{
  "query": "snake whistle night",
  "limit": 3,
  "source": "local",
  "vibe": null,
  "include_external": false,
  "use_cache": true,
  "local_count": 12,
  "external_count": 0,
  "matches": [
    {
      "id": "speckled_band",
      "title": "Пёстрая лента",
      "original_title": "The Adventure of the Speckled Band",
      "display_title": "Пёстрая лента (The Adventure of the Speckled Band)",
      "score": 3,
      "matched_words": ["night", "snake", "whistle"],
      "vibes": ["creepy", "dangerous", "mystery"],
      "summary": "A case about a mysterious death, a whistle at night, and a hidden danger inside a room.",
      "explanation": "Matched clues: night, snake, whistle.",
      "source": "local",
      "source_type": "local",
      "source_url": null,
      "similarity": 100
    }
  ]
}
```

### Import from Open Library

```http
POST /import/openlibrary
```

Request body:

```json
{
  "title": "The Hound of the Baskervilles"
}
```

This endpoint imports metadata from Open Library and stores it in the local JSON dataset.

## Source Modes

The `/match` endpoint supports three source modes:

```text
local    - search only in the local curated dataset
external - search only in external Open Library results
all      - search in both local and external sources
```

The old query parameter `include_external=true` is kept for backward compatibility and works like `source=all`.

## Vibe Matching

The project supports lightweight vibe-based matching.

Examples:

```text
creepy
gothic
dark
cozy
christmas
adventure
tragic
cipher
puzzle
```

Russian vibe aliases are also supported, for example:

```text
жуткие -> creepy
страшные -> creepy
мрачные -> dark
уютный -> cozy
приключения -> adventure
```

Example:

```http
POST /match?vibe=creepy
```

Request body:

```json
{
  "query": "scary gothic mystery"
}
```

## Data Enrichment Scripts

Add English metadata:

```bash
python -m scripts.enrich_english_cases
```

Add vibe metadata:

```bash
python -m scripts.enrich_vibes
```

Import one title from Open Library:

```bash
python -m scripts.import_openlibrary "The Hound of the Baskervilles"
```

Bulk import titles from file:

```bash
python -m scripts.import_openlibrary --file data/import_titles.txt
```

## Tests

Run tests locally:

```bash
python -m pytest
```

Run tests through Docker Compose:

```bash
docker compose --profile test run --rm tests
```

## Cache

External Open Library search results are cached in:

```text
data/external_cache.json
```

This file is generated at runtime and should not be committed to the repository.

## Limitations

This project uses simple keyword-based matching. It does not use machine learning, embeddings, semantic search, or full-text analysis.

External search depends on Open Library availability and may be slower than local search. Cached results help reduce repeated external requests.

The project is designed as a portfolio MVP, not as a production-grade search engine.

## Purpose

This project was built as a portfolio API project to demonstrate:

- FastAPI application structure
- JSON-based data storage
- matching logic
- external API integration
- caching
- Docker Compose usage
- automated testing
- clean API design

---

# Русская версия

# Sherlock Story Finder API

Небольшой проект на FastAPI, который помогает определить произведение о Шерлоке Холмсе по примерному описанию сюжета, уликам, ключевым словам или атмосфере.

Проект умеет искать по локальной вручную подготовленной базе и при необходимости подключать внешний источник Open Library.

## Возможности

- Поиск произведений о Шерлоке Холмсе по сюжетным уликам
- Поддержка запросов на английском и русском языках
- Чистый английский вывод результатов `/match`
- Локальная база произведений о Шерлоке Холмсе
- Внешний поиск через Open Library
- Кэширование внешнего поиска
- Режимы источников: `local`, `external`, `all`
- Поиск по атмосфере, например `creepy`, `gothic`, `cozy`, `adventure`
- Фильтрация по vibe через API и консольный режим
- REST API на FastAPI
- Консольный интерфейс
- Docker Compose
- Автоматические тесты на pytest

## Технологии

- Python
- FastAPI
- Pydantic
- Requests
- pytest
- Docker Compose
- Open Library API

## Структура проекта

```text
sherlock_story_finder_ru/
├── app/
│   ├── api.py
│   ├── cases.py
│   ├── external_cache.py
│   ├── external_sources.py
│   ├── main.py
│   ├── matcher.py
│   └── vibes.py
├── data/
│   ├── cases.json
│   └── import_titles.txt
├── scripts/
│   ├── enrich_english_cases.py
│   ├── enrich_vibes.py
│   └── import_openlibrary.py
├── tests/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Установка

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

Для Linux/macOS:

```bash
source .venv/bin/activate
```

## Запуск консольного приложения

```bash
python -m app.main
```

Пример:

```text
Sherlock Story Finder
Describe a Sherlock Holmes case: snake whistle night
Optional vibe filter, for example creepy/cozy/adventure:

Possible matches:
1. Пёстрая лента (The Adventure of the Speckled Band) — similarity: 100%
   Clues: night, snake, whistle
   Vibes: creepy, dangerous, mystery
   Explanation: Matched clues: night, snake, whistle.
   Summary: A case about a mysterious death, a whistle at night, and a hidden danger inside a room.
```

## Локальный запуск API

```bash
python -m uvicorn app.api:app --host 127.0.0.1 --port 8000 --reload
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Запуск через Docker Compose

```bash
docker compose up --build
```

API будет доступно по адресу:

```text
http://127.0.0.1:8000
```

Swagger UI:

```text
http://127.0.0.1:8000/docs
```

Остановка контейнеров:

```bash
docker compose down
```

Запуск тестов через Docker Compose:

```bash
docker compose --profile test run --rm tests
```

Примечание: для сборки Docker-образа нужен доступ к базовому Python-образу из Dockerfile.

## API endpoints

### Корневой endpoint

```http
GET /
```

Возвращает простой статус API.

### Список дел

```http
GET /cases
```

Возвращает все локальные карточки произведений.

### Получить дело по id

```http
GET /cases/{case_id}
```

Пример:

```http
GET /cases/hound_of_baskervilles
```

### Список vibe-тегов

```http
GET /vibes
```

Возвращает все доступные vibe-теги из локальной базы.

### Поиск произведения

```http
POST /match
```

Тело запроса:

```json
{
  "query": "snake whistle night"
}
```

Дополнительные query-параметры:

```text
limit=3
source=local | external | all
vibe=creepy
use_cache=true
```

Примеры:

```http
POST /match?source=local
POST /match?source=external
POST /match?source=all
POST /match?source=local&vibe=creepy
POST /match?source=all&vibe=creepy&use_cache=true
```

Пример ответа:

```json
{
  "query": "snake whistle night",
  "limit": 3,
  "source": "local",
  "vibe": null,
  "include_external": false,
  "use_cache": true,
  "local_count": 12,
  "external_count": 0,
  "matches": [
    {
      "id": "speckled_band",
      "title": "Пёстрая лента",
      "original_title": "The Adventure of the Speckled Band",
      "display_title": "Пёстрая лента (The Adventure of the Speckled Band)",
      "score": 3,
      "matched_words": ["night", "snake", "whistle"],
      "vibes": ["creepy", "dangerous", "mystery"],
      "summary": "A case about a mysterious death, a whistle at night, and a hidden danger inside a room.",
      "explanation": "Matched clues: night, snake, whistle.",
      "source": "local",
      "source_type": "local",
      "source_url": null,
      "similarity": 100
    }
  ]
}
```

### Импорт из Open Library

```http
POST /import/openlibrary
```

Тело запроса:

```json
{
  "title": "The Hound of the Baskervilles"
}
```

Endpoint импортирует метаданные из Open Library и сохраняет их в локальную JSON-базу.

## Режимы источников

Endpoint `/match` поддерживает три режима источников:

```text
local    - поиск только по локальной базе
external - поиск только по внешним результатам Open Library
all      - поиск по локальной базе и внешним источникам
```

Старый параметр `include_external=true` оставлен для совместимости и работает как `source=all`.

## Поиск по атмосфере

Проект поддерживает лёгкий поиск по атмосфере произведения.

Примеры:

```text
creepy
gothic
dark
cozy
christmas
adventure
tragic
cipher
puzzle
```

Также поддерживаются русские alias-значения:

```text
жуткие -> creepy
страшные -> creepy
мрачные -> dark
уютный -> cozy
приключения -> adventure
```

Пример:

```http
POST /match?vibe=creepy
```

Тело запроса:

```json
{
  "query": "scary gothic mystery"
}
```

## Скрипты обогащения данных

Добавить английские метаданные:

```bash
python -m scripts.enrich_english_cases
```

Добавить vibe-метаданные:

```bash
python -m scripts.enrich_vibes
```

Импортировать одно произведение из Open Library:

```bash
python -m scripts.import_openlibrary "The Hound of the Baskervilles"
```

Массовый импорт произведений из файла:

```bash
python -m scripts.import_openlibrary --file data/import_titles.txt
```

## Тесты

Запуск локально:

```bash
python -m pytest
```

Запуск через Docker Compose:

```bash
docker compose --profile test run --rm tests
```

## Кэш

Результаты внешнего поиска через Open Library кэшируются в файле:

```text
data/external_cache.json
```

Этот файл создаётся во время работы приложения и не должен попадать в репозиторий.

## Ограничения

Проект использует простой keyword-based matching. Он не использует машинное обучение, embeddings, semantic search или анализ полных текстов произведений.

Внешний поиск зависит от доступности Open Library и может работать медленнее локального поиска. Кэширование помогает не повторять одинаковые внешние запросы.

Проект сделан как portfolio MVP, а не как production-grade поисковая система.

## Цель проекта

Проект создан как портфолио API-проект, чтобы показать:

- структуру FastAPI-приложения
- хранение данных в JSON
- логику сопоставления
- интеграцию с внешним API
- кэширование
- использование Docker Compose
- автоматические тесты
- аккуратный дизайн API