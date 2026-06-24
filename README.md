# Sherlock Story Finder API

Sherlock Story Finder API is a small FastAPI project that helps identify Sherlock Holmes stories by a short plot description.

The user sends a vague description of a Sherlock Holmes case, and the API returns the most likely matching stories with matched clues and a similarity score.

## Features

- Search Sherlock Holmes stories by plot description
- Return top matching cases
- Show matched clues
- Show similarity score
- List available cases
- Import case metadata from Open Library by title
- Store cases in a local JSON file

## Tech Stack

- Python
- FastAPI
- Pydantic
- Requests
- pytest
- Open Library API

## Project Structure

```text
sherlock_story_finder_ru/
├── app/
│   ├── __init__.py
│   ├── api.py
│   ├── cases.py
│   ├── main.py
│   └── matcher.py
├── data/
│   ├── cases.json
│   └── import_titles.txt
├── scripts/
│   ├── __init__.py
│   └── import_openlibrary.py
├── tests/
│   ├── test_api.py
│   ├── test_cases.py
│   ├── test_import_openlibrary.py
│   └── test_matcher.py
├── pytest.ini
├── requirements.txt
└── README.md
```

## Installation

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Console Version

```bash
python -m app.main
```

Example input:

```text
там была змея и свист ночью
```

## Run API

```bash
uvicorn app.api:app --reload
```

Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

### Health Check

```http
GET /
```

Example response:

```json
{
  "message": "Sherlock Story Finder API is running"
}
```

### List Cases

```http
GET /cases
```

Example response:

```json
{
  "count": 3,
  "cases": [
    {
      "id": "speckled_band",
      "title": "Пёстрая лента",
      "type": "story",
      "keywords": ["змея", "свист", "ночь", "отчим", "комната"],
      "summary": "Дело о загадочной смерти девушки, ночном свисте и опасности, скрытой в комнате."
    }
  ]
}
```

### Match Case

```http
POST /match
```

Example request:

```json
{
  "query": "там была змея и свист ночью"
}
```

Example response:

```json
{
  "query": "там была змея и свист ночью",
  "matches": [
    {
      "title": "Пёстрая лента",
      "score": 3,
      "matched_words": ["змея", "ночью", "свист"],
      "summary": "Дело о загадочной смерти девушки, ночном свисте и опасности, скрытой в комнате.",
      "confidence": 100
    }
  ]
}
```

### Import From Open Library

```http
POST /import/openlibrary
```

Example request:

```json
{
  "title": "A Study in Scarlet"
}
```

Example response:

```json
{
  "imported": true,
  "message": "Case imported successfully.",
  "case": {
    "id": "a_study_in_scarlet",
    "title": "A Study in Scarlet",
    "type": "imported",
    "keywords": ["Sherlock Holmes", "Detective fiction"],
    "summary": "First published in 1887. Subjects: Sherlock Holmes, Detective fiction.",
    "source": "Open Library",
    "source_url": "https://openlibrary.org/works/OL123W"
  }
}
```

## Bulk Import

Add titles to:

```text
data/import_titles.txt
```

Run:

```bash
python -m scripts.import_openlibrary --file data/import_titles.txt
```

## Tests

```bash
python -m pytest
```

## Current Limitations

- Matching is based on simple keyword overlap
- The score is a similarity score, not a real probability
- Open Library may not always return detailed plot descriptions
- Network requests may fail or time out

## Project Purpose

The project demonstrates basic text matching, FastAPI endpoints, JSON data storage, API integration, and automated tests.

---

# Sherlock Story Finder API на русском

Sherlock Story Finder API - это небольшой проект на FastAPI, который помогает определить рассказ или повесть о Шерлоке Холмсе по краткому описанию сюжета.

Пользователь отправляет примерное описание дела, а API возвращает наиболее подходящие варианты, найденные совпавшие улики и оценку похожести.

## Возможности

- Поиск произведений о Шерлоке Холмсе по описанию сюжета
- Возврат наиболее похожих дел
- Показ совпавших улик
- Показ оценки похожести
- Получение списка доступных дел
- Импорт метаданных из Open Library по названию
- Хранение дел в локальном JSON-файле

## Стек технологий

- Python
- FastAPI
- Pydantic
- Requests
- pytest
- Open Library API

## Установка

Создайте виртуальное окружение:

```bash
python -m venv .venv
```

Активируйте его на Windows:

```bash
.venv\Scripts\activate
```

Установите зависимости:

```bash
pip install -r requirements.txt
```

## Запуск консольной версии

```bash
python -m app.main
```

Пример ввода:

```text
там была змея и свист ночью
```

## Запуск API

```bash
uvicorn app.api:app --reload
```

Swagger-документация будет доступна по адресу:

```text
http://127.0.0.1:8000/docs
```

## Основные endpoints

### Проверка работы API

```http
GET /
```

### Получить список дел

```http
GET /cases
```

### Найти дело по описанию

```http
POST /match
```

Пример запроса:

```json
{
  "query": "там была змея и свист ночью"
}
```

### Импортировать дело из Open Library

```http
POST /import/openlibrary
```

Пример запроса:

```json
{
  "title": "A Study in Scarlet"
}
```

## Массовый импорт

Добавьте названия произведений в файл:

```text
data/import_titles.txt
```

Запустите импорт:

```bash
python -m scripts.import_openlibrary --file data/import_titles.txt
```

## Тесты

```bash
python -m pytest
```

## Текущие ограничения

- Поиск основан на простом совпадении ключевых слов
- Оценка является показателем похожести, а не настоящей вероятностью
- Open Library не всегда возвращает подробное описание сюжета
- Сетевые запросы могут завершаться ошибкой или таймаутом

## Назначение проекта

Проект показывает работу с простым текстовым поиском, FastAPI endpoints, JSON-хранилищем, внешним API и автоматическими тестами.
